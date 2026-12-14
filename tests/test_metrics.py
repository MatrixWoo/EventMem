from eventmem.evaluation.metrics import memory_accuracy, spl, success


def test_success_threshold():
    assert success(0.5)
    assert success(1.0)
    assert not success(1.5)


def test_spl_perfect_run():
    assert spl([True, True], [2.0, 3.0], [2.0, 3.0]) == 1.0


def test_spl_failed_run():
    assert spl([False], [2.0], [10.0]) == 0.0


def test_memory_accuracy():
    predicted = {"mug": "shelf", "apple": "fridge"}
    truth = {"mug": "shelf", "apple": "table"}
    assert memory_accuracy(predicted, truth) == 0.5
