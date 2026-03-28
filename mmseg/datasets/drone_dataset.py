from mmseg.registry import DATASETS
from .basesegdataset import BaseSegDataset

@DATASETS.register_module()
class DroneDataset(BaseSegDataset):

    METAINFO = dict(
        classes=('background','road','bridge','water_body','utility','built_up_area_1', 'built_up_area_2', 'built_up_area_3', 'built_up_area_4'),
        palette=[
            [0,0,0],        # background
            [128,64,128],   # road
            [70,70,70],     # bridge
            [107,142,35],   # water_body
            [0,0,142],      # utility
            [235,0,245],    # built_up_area_1
            [0,235,245],    # built_up_area_2
            [245,235,235],  # built_up_area_3
            [235,245,0]     # built_up_area_4
        ]
    )

    def __init__(self, **kwargs):
        super().__init__(
            img_suffix='.tif',
            seg_map_suffix='.png',
            reduce_zero_label=False,  # background is a valid class
            ignore_index=255,         # explicitly ignore regions
            **kwargs
        )