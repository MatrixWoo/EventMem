"""Smoke test: verify imports and, optionally, that AI2-THOR launches."""


from pathlib import Path

from ai2thor.controller import Controller
from ai2thor.platform import CloudRendering
from PIL import Image

output_dir = Path("results/smoke_test")
output_dir.mkdir(parents=True, exist_ok=True)

controller = Controller(
    platform=CloudRendering,
    scene="FloorPlan1",
    width=480,
    height=480,
    gridSize=0.25,
    rotateStepDegrees=90,
    visibilityDistance=1.5,
    renderDepthImage=True,
    renderInstanceSegmentation=True,
)

try:
    event = controller.last_event

    Image.fromarray(event.frame).save(
        output_dir / "rgb.png"
    )

    Image.fromarray(
        event.instance_segmentation_frame
    ).save(output_dir / "segmentation.png")

    visible_objects = [
        obj for obj in event.metadata["objects"]
        if obj["visible"]
    ]

    for obj in visible_objects:
        print(
            obj["objectType"],
            obj["position"]
        )

    print("Agent:", event.metadata["agent"])

    event = controller.step(action="MoveAhead")

    print(
        "Move success:",
        event.metadata["lastActionSuccess"]
    )

    Image.fromarray(event.frame).save(
        output_dir / "after_move.png"
    )

finally:
    controller.stop()

