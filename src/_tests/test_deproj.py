import napari
import fish_feats.MainImage as mi
from fish_feats.Naparing import FishFeats
import fish_feats.Configuration as cf
from fish_feats.DeProject import NapaDeProject

def test_deproj():
    """
    Test function to deproj the results
    """
    ## initialize all project
    viewer = napari.Viewer(show=False)
    ffeats = FishFeats(viewer)
    test_img = "./src/_tests/files/imaris0_crop.tif"
    ffeats.mig = mi.MainImage()
    mig = ffeats.mig
    mig.open_image(test_img)
    ffeats.cfg = cf.Configuration(ffeats.mig.save_filename(), show=False)
    assert not mig.hasCells()
    ffeats.load_all_previous_files()
    assert mig.hasCells()

    ## test deproj
    deproj = NapaDeProject(ffeats)
    deproj.deproj_measure()
    ## check that the measure happened well
    assert "Deproj results" in viewer.window.dock_widgets
    deproj_wid = viewer.window.dock_widgets["Deproj results"]
    df = deproj_wid.df
    assert df.size > 1000 ## has results
    assert "CellLabel" in df.columns ## should have the CellLabel column
    

if __name__ == "__main__":
    test_deproj()