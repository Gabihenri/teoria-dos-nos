from math import comb

def energy_from_fibre_sizes(sizes):
    return sum(comb(n, 2) for n in sizes)

def test_energy_and_deficit_are_distinct_fibre_statistics():
    # Two partitions of 8 inputs into 4 nonempty fibres, both deficit 4,
    # but with different collision energies.
    assert energy_from_fibre_sizes([2, 2, 2, 2]) == 4
    assert energy_from_fibre_sizes([5, 1, 1, 1]) == 10

def test_reported_six_by_six_census_totals():
    histogram = {
        2:1,3:304,4:9760,5:106420,6:590040,7:1982436,
        8:4519738,9:7781155,10:10858440,11:12814580,
        12:13120577,13:11898006,14:9838450,15:7222960,
        16:5303535,17:3582237,18:2508846,19:1505745,
        20:1006965,21:557040,22:317730,23:117675,
        24:84660,25:42690,26:14040,27:2880,28:2880,
        29:720,32:1251
    }
    assert sum(histogram.values()) == 95_791_761
    assert histogram[32] == 1_251
    assert not ({30, 31} & histogram.keys())
