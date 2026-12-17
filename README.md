# Multicam and Le2i for single-image fall detection

This repository provides frame indices, training and evaluation splits, and COCO-format person bounding boxes for the Multicam and Le2i fall detection datasets. Each selected frame contains one annotated person labeled `fall` or `nonfall`. You can inspect the annotations without downloading the videos or reconstruct the images locally with [restore.py](restore.py).

[All 382 video files and frame ranges](VIDEO_FRAMES.md) · [Multicam annotations](Multicam/annotations) · [Le2i annotations](Le2i/annotations)

## Dataset splits

| Dataset | Split | Video files | Fall | Non-fall | Total frames |
|---|---|---:|---:|---:|---:|
| Multicam | Training | 168 | 6,921 | 10,020 | 16,941 |
| Multicam | Evaluation | 24 | 993 | 1,423 | 2,416 |
| Le2i | Training | 131 | 2,573 | 47,460 | 50,033 |
| Le2i | Evaluation | 59 | 924 | 19,948 | 20,872 |

**Multicam.** Cameras 1–7 provide the training views and camera 8 provides the evaluation view for all 24 scenarios. This protocol tests a held-out viewpoint of the same events. For scenarios 1–23, the class windows correspond to `data_tuple3.csv` in the [dataset mirror](https://www.kaggle.com/datasets/soumicksarker/multiple-cameras-fall-dataset/versions/2). For scenario 24, the selection takes every tenth frame within the listed interval for each camera. All selected frames in that scenario are non-fall.

**Le2i.** The split assigns source files within each of six scene folders to training or evaluation. The [video manifest](Le2i/videos.csv) gives the exact assignments. Use the listed frames rather than every frame in each file.

## Verify the annotations

Run these commands from the repository root with Python 3.9 or later. Verification uses only the Python standard library and does not require the videos.

```bash
python restore.py --package Multicam
python restore.py --package Le2i
```

The script checks file hashes, image and annotation IDs, class labels, frame indices and per-video counts. Expect 19,357 frame mappings for Multicam and 70,905 for Le2i.

## Reconstruct the images

Obtain the original AVI files from the [Multicam provider](https://www.iro.umontreal.ca/~labimage/Dataset/) or the [Le2i provider](https://doi.org/10.25666/DATAUBFC-2024-04-09). Extract the archives, including the six scene archives for Le2i. Keep the original names and video files. The script checks the SHA-256 of each AVI before decoding.

Set `--source` to the directory above `dataset` for Multicam or above the scene directories for Le2i. Example paths:

```text
originals/Multicam/dataset/chute01/cam1.avi
originals/Le2i/Coffee_room_01/Videos/video (1).avi
originals/Le2i/Home_01/Videos/video (3).avi
originals/Le2i/Lecture room/video (2).avi
originals/Le2i/Office/video (1).avi
```

Le2i may have an extra directory named after the scene archive, for example `Home_01/Home_01/Videos/video (3).avi` or `Lecture_room/Lecture room/video (2).avi`. The script accepts either layout.

Install OpenCV and run the command for your dataset. Each output directory must be new.

```bash
python -m pip install opencv-python
python restore.py --package Multicam --source originals/Multicam --output restored/Multicam
python restore.py --package Le2i --source originals/Le2i --output restored/Le2i
```

Omit `--output` to check the source videos without writing images. With `--output`, each dataset gets its own `train2017/` and `val2017/` PNG directories and a copy of `annotations/`. Frames retain their native resolution. Decoders and PNG encoders may produce different bytes across platforms.

## File format

| File | Contents |
|---|---|
| `annotations/instances_train2017.json` | Training images, categories and bounding boxes |
| `annotations/instances_val2017.json` | Evaluation images, categories and bounding boxes |
| `frames.csv` | Source video, filename, decoder index, split, image ID, annotation ID and class for each selected frame |
| `videos.csv` | Source paths and hashes, dimensions, frame ranges, splits and class counts |
| `SHA256SUMS` | Checksums for the two JSON files and the two CSV files |

Use the dataset, split and `image_id` together to identify an image. Category `1` is `nonfall` and category `2` is `fall`. A COCO box is `[left, top, width, height]` in pixels. Use `bbox` for detection. The Le2i segmentation polygons are rectangles. Multicam has no segmentation masks.

The `decode_index_0` column is ready to use. For example, `Coffee_room_01_video (1)_000048.png` is decoded at index 47, while `chute01_cam1_001083.png` is decoded at index 1083. Do not apply another offset.

Multicam annotation IDs start at zero. Check whether your evaluator reserves annotation ID zero for unmatched detections.

## Sources and attribution

Please cite the original datasets when using these annotations.

- **Multicam:** E. Auvinet, C. Rougier, J. Meunier, A. St-Arnaud and J. Rousseau, [Multiple Cameras Fall Dataset](https://www.iro.umontreal.ca/~labimage/Dataset/), Technical Report 1350, DIRO, Université de Montréal, 2010.
- **Le2i:** J. Dubois and J. Miteran, [Fall Detection Dataset](https://doi.org/10.25666/DATAUBFC-2024-04-09), dataUBFC, 2014. See also [Charfi et al., Journal of Electronic Imaging 22(4), 041106 (2013)](https://doi.org/10.1117/1.JEI.22.4.041106).

The source videos and extracted images are not included. These adapted COCO annotations are separate from the original releases. See the [Multicam annotation notes](Multicam/README.md) and [Le2i annotation notes](Le2i/README.md) for the origin of the labels and boxes. The original Le2i dataset is distributed under [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). Consult the respective providers for terms governing the source material. The COCO metadata does not grant additional rights to the original media.
