from scripts.verify_stage583cz3ah7_321_exact_witness import (
    GENERATORS, ESSENTIAL, LABELS, TOGGLE, verify,
)


def test_exact_certificate_recomputes():
    result = verify()
    assert result["distinct_residual_label_count"] == 4
    assert result["components"] == [list(ESSENTIAL)]


def test_redundant_generator_has_three_elements():
    assert GENERATORS[TOGGLE].bit_count() == 3


def test_residual_labels_are_four_distinct_nonempty_subsets():
    values = set(LABELS.values())
    assert len(values) == 4
    assert all(value for value in values)
    assert all(not (value & ~GENERATORS[TOGGLE]) for value in values)


def test_labels_form_a_four_element_poset_not_a_chain():
    values = set(LABELS.values())
    assert values == {2, 256, 258, 262}
    assert (2 & 256) == 0  # the singleton labels are incomparable
    assert (2 & 258) == 2
    assert (256 & 258) == 256
    assert (258 & 262) == 258
