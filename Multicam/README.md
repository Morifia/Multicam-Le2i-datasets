# Multicam: annotation sources

**Original videos.** E. Auvinet, C. Rougier, J. Meunier, A. St-Arnaud and J. Rousseau, [Multiple Cameras Fall Dataset](https://www.iro.umontreal.ca/~labimage/Dataset/), Technical Report 1350, DIRO, Université de Montréal, July 2010. Please cite the [original technical report](https://www.iro.umontreal.ca/~labimage/Dataset/technicalReport.pdf). Obtain the videos from the provider under its terms.

**Class labels.** For scenarios 1–23 the selected class intervals correspond to `data_tuple3.csv` distributed in [soumicksarker's Kaggle mirror, version 2](https://www.kaggle.com/datasets/soumicksarker/multiple-cameras-fall-dataset/versions/2). This CSV is separate from the university's video archive. Where intervals overlap, use the per-frame categories in [frames.csv](frames.csv). For scenario 24, the listed frames are sampled at a stride of ten and labeled `nonfall`.

**Boxes and splits.** The university video archive does not supply the person boxes in this COCO adaptation. The two [annotation files](annotations) contain one box per selected frame. The training views are cameras 1–7 and the evaluation view is camera 8. [videos.csv](videos.csv) gives the camera assignments, source hashes and selected ranges.

Category `1` is `nonfall` and category `2` is `fall`. Bounding boxes use `[left, top, width, height]` in pixels. Frame numbers in filenames equal zero-based decoder indices. No videos or extracted images are included.

[Reconstruction instructions](../README.md#reconstruct-the-images) · [Video and frame list](../VIDEO_FRAMES.md#multicam)
