
# AI-assisted (ChatGPT), checked by me

import pytest
import algorithms
import billing
import models
import vps


# Starter tests

def test_binary_search_finds_item():
    assert algorithms.binary_search([3, 8, 15, 21], 15) == 2


def test_standard_parcel_charge():
    p = models.make_parcel(
        "VPS1001", "Sri Ganesh Stores", "Madurai", 2.5, "standard"
    )
    assert p.charge() == 100


def test_round_up_kg_rounds_up():
    assert billing.round_up_kg(2.3) == 3


def test_summary_command(capsys):
    assert vps.main(["summary", "data/bookings.csv"]) == 0
    assert "Valid bookings: 11" in capsys.readouterr().out


# Additional tests

def test_binary_search_missing():
    assert algorithms.binary_search([1, 3, 5], 4) == -1


def test_merge_sort():
    assert algorithms.merge_sort([5, 2, 4, 1]) == [1, 2, 4, 5]


def test_find_duplicates():
    assert algorithms.find_duplicates(["A", "B", "A"]) == ["A"]


def test_top_k_heaviest():
    assert algorithms.top_k_heaviest([("A", 2), ("B", 5)], 1) == ["B"]


def test_shortest_route():
    graph = algorithms.build_graph([("A", "B", 5), ("B", "C", 3)])
    assert algorithms.shortest_route(graph, "A", "C") == (8, ["A", "B", "C"])


def test_fragile_charge():
    p = models.make_parcel("VPS1002", "Shop", "Chennai", 12, "fragile")
    assert p.charge() == 305


def test_invalid_parcel():
    with pytest.raises(ValueError):
        models.make_parcel("BAD", "Shop", "Chennai", 2, "standard")


def test_invalid_status():
    p = models.make_parcel("VPS1003", "Shop", "Madurai", 2, "standard")
    p.advance()
    p.advance()
    p.advance()

    with pytest.raises(models.InvalidStatusError):
        p.advance()


def test_hub_duplicate():
    hub = models.Hub("Trichy")
    p = models.make_parcel("VPS1004", "Shop", "Madurai", 2, "standard")
    hub.add(p)

    with pytest.raises(ValueError):
        hub.add(p)


def test_parse_amount():
    assert billing.parse_amount("Rs 1,250") == 1250


def test_chargeable_weight():
    assert billing.chargeable_weight(2, 40, 30, 20) == 5


def test_discount_boundary():
    assert billing.discount_percent(5000) == 5


def test_add_line_independent_lists():
    billing.add_line("First", 100)
    second = billing.add_line("Second", 90)
    assert second == [{"description": "Second", "amount": 90}]


def test_invoice_total():
    result = billing.invoice_total([{"amount": 3000}, {"amount": 2500}])
    assert result == {
        "subtotal": 5500,
        "discount": 275,
        "gst": 940,
        "total": 6165
    }
