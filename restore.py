"""Check a release and optionally reconstruct its selected PNG images from local AVI files."""

import argparse
import csv
import hashlib
import json
from pathlib import Path
import shutil


SPLITS = ('train2017', 'val2017')


def digest(path):
    result = hashlib.sha256()
    with path.open('rb') as stream:
        while block := stream.read(1024 * 1024):
            result.update(block)
    return result.hexdigest()


def records(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        yield from csv.DictReader(stream)


def child(root, name):
    path = (root / name).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError(f'Outside the supplied directory: {name}')
    return path


def check(package, source=None):
    for line in (package / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        expected, name = line.split('  ', 1)
        if digest(child(package, name)) != expected:
            raise ValueError(f'Package checksum mismatch: {name}')
    images = {}
    annotations = {}
    names = set()
    for split in SPLITS:
        data = json.loads((package / 'annotations' / f'instances_{split}.json').read_bytes())
        for image in data['images']:
            key = split, image['id']
            if key in images or (split, image['file_name']) in names:
                raise ValueError(f'Image ID or filename reused: {key}')
            names.add((split, image['file_name']))
            images[key] = image['file_name']
        for ann in data['annotations']:
            key = split, ann['image_id']
            if key not in images or key in annotations or ann['category_id'] not in (1, 2):
                raise ValueError(f'Unexpected annotation: {key}')
            annotations[key] = ann['id'], ann['category_id']
    selections = {}
    for row in records(package / 'frames.csv'):
        split, name = row['split'], row['file_name']
        if Path(name).name != name or not name.endswith('.png') or images.pop((split, int(row['image_id']))) != name:
            raise ValueError(f'Invalid COCO mapping: {name}')
        if annotations.pop((split, int(row['image_id'])), None) != (int(row['annotation_id']), int(row['category_id'])):
            raise ValueError(f'Invalid annotation mapping: {name}')
        frames = selections.setdefault(row['source_video'], {})
        index = int(row['decode_index_0'])
        if index < 0 or index in frames:
            raise ValueError(f'Invalid or duplicate index: {name}')
        frames[index] = (split, name, int(row['file_frame']), int(row['category_id']))
    jobs = []
    for row in records(package / 'videos.csv'):
        name = row['source_video']
        path = None
        if source is not None:
            path = child(source, name)
            if not path.is_file() and row['archive'] != 'dataset.zip':
                path = child(source, Path(row['archive']).with_suffix('') / name)
            if not path.is_file():
                raise FileNotFoundError(f'Missing source AVI: {name}. Check the --source directory.')
            if digest(path) != row['source_sha256']:
                raise ValueError(f'Source SHA-256 mismatch: {name}. Use the original AVI without transcoding.')
        frames = selections.pop(name)
        if len(frames) != int(row['selected_count']):
            raise ValueError(f'Incorrect frame count: {name}')
        falls = 0
        for index, (split, filename, number, category) in frames.items():
            if (split != row['split'] or index >= int(row['decoded_frames'])
                    or number != index + int(row['file_frame_base'])
                    or number != int(Path(filename).stem.rsplit('_', 1)[-1])):
                raise ValueError(f'Invalid split or frame index: {filename}')
            falls += category == 2
        if falls != int(row['fall_count']) or len(frames) - falls != int(row['nonfall_count']):
            raise ValueError(f'Incorrect class counts: {name}')
        jobs.append((path, frames))
    if selections or images or annotations:
        raise ValueError('Incomplete frame mapping')
    return jobs


def restore(jobs, package, output):
    import cv2
    output.mkdir(parents=True, exist_ok=False)
    (output / 'annotations').mkdir()
    for split in SPLITS:
        (output / split).mkdir()
        shutil.copyfile(package / 'annotations' / f'instances_{split}.json',
                        output / 'annotations' / f'instances_{split}.json')
    for path, frames in jobs:
        video = cv2.VideoCapture(str(path))
        try:
            if not video.isOpened():
                raise OSError(f'Cannot open video: {path}')
            for index in range(max(frames) + 1):
                if not video.grab():
                    raise ValueError(f'Cannot read {path} at index {index}')
                if index in frames:
                    split, filename, _, _ = frames[index]
                    ok, frame = video.retrieve()
                    if not ok or not cv2.imwrite(str(output / split / filename), frame):
                        raise OSError(f'Cannot restore {filename}')
        finally:
            video.release()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Verify annotation mappings and optionally restore PNGs.')
    parser.add_argument('--package', type=Path, required=True, help='Dataset directory: Multicam or Le2i')
    parser.add_argument('--source', type=Path, help='Root of the extracted source videos')
    parser.add_argument('--output', type=Path, help='New COCO directory; omit for read-only verification')
    args = parser.parse_args()
    if args.output is not None and args.source is None:
        parser.error('--output requires --source')
    if args.output is not None and args.output.exists():
        parser.error('--output must be a new directory')
    jobs = check(args.package, args.source)
    print(f'Checked {len(jobs)} video records and {sum(len(frames) for _, frames in jobs):,} frame mappings.')
    if args.source is not None:
        print('All source video hashes match.')
    if args.output is not None:
        restore(jobs, args.package, args.output)
        print(f'Restored: {args.output}')
