from pathlib import Path
import numpy as np
import napari
import fish_feats.MainImage as mi
from fish_feats.Naparing import FishFeats
import fish_feats.Configuration as cf

def test_stardist_nuclei_segmentation():
    """ Test option to segment nuclei in 2D+stitch with stardist """
    viewer = napari.Viewer(show=False)
    ffeats = FishFeats(viewer)
    test_files = Path(__file__).parent / "files"

    ffeats.mig = mi.MainImage()
    mig = ffeats.mig
    test_img = test_files / "imaris0_crop.tif"
    mig.open_image(str(test_img))
    ffeats.cfg = cf.Configuration(mig.save_filename(), show=False)
    results_dir = test_files / "results"
    mig.load_separated_staining(
        str(results_dir / "imaris0_crop_junctionsStaining.tif"),
        str(results_dir / "imaris0_crop_nucleiStaining.tif"),
    )

    mig.do_segmentation_stardist(
        threshold=0.55,
        overlap=0.1,
        assoMethod="Munkres",
        associationlim=3,
        threshold_overlap=0.25,
    )

    nuclei = mig.get_segmented_nuclei()
    assert mig.hasNuclei()
    assert nuclei is not None
    assert nuclei.shape == mig.nucstain.shape
    assert np.unique(nuclei).size > 10

if __name__ == "__main__":
    test_stardist_nuclei_segmentation()