# Le2i: annotation sources

**Original videos and annotations.** Julien Dubois and Johel Miteran, [Fall Detection Dataset](https://doi.org/10.25666/DATAUBFC-2024-04-09), dataUBFC, 2014. The [source record](https://search-data.ubfc.fr/FR-13002091000019-2024-04-09_Fall-Detection-Dataset.html) specifies [CC BY-NC-SA 3.0](https://creativecommons.org/licenses/by-nc-sa/3.0/). The original videos and extracted images are not included here.

**Class labels and boxes.** The source archive includes text annotations for 130 files in the Coffee room and Home folders. For the selected frames in these folders, the fall class follows the source start and end frames, including both endpoints. Some box coordinates differ from the source text files. The archive contains no corresponding text annotations for the 60 Lecture room and Office files. Their class labels and boxes are part of the adapted detection annotations and should not be attributed to the original providers.

**Format.** The [COCO files](annotations) contain one person box per selected frame in `[left, top, width, height]` pixel coordinates. Category `1` is `nonfall` and category `2` is `fall`. The segmentation polygons represent rectangles. The [frame manifest](frames.csv) maps one-based filename numbers to zero-based decoder indices. The [video manifest](videos.csv) lists the split for each source file.

**Requested citation.** In addition to the dataset record above, please cite I. Charfi, J. Miteran, J. Dubois, M. Atri and R. Tourki, [Optimized spatio-temporal descriptors for real-time fall detection: comparison of support vector machine and Adaboost-based classification](https://doi.org/10.1117/1.JEI.22.4.041106), Journal of Electronic Imaging 22(4), 041106 (2013).

[Reconstruction instructions](../README.md#reconstruct-the-images) · [Video and frame list](../VIDEO_FRAMES.md#le2i)
