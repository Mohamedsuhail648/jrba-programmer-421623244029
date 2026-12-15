
# AI-assisted (ChatGPT), checked by me

import argparse
import csv
import json
import os
import sys

from models import Hub, make_parcel
from algorithms import build_graph, shortest_route


def load_bookings(path):
    hub = Hub("Tiruchirappalli")
    rejected = []

    try:
        with open(path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)

            for row in reader:
                line_number = reader.line_num

                if not row or all(not value.strip() for value in row):
                    continue

                values = [value.strip() for value in row]

                try:
                    if len(values) != 5:
                        raise ValueError("Expected exactly 5 values")

                    parcel_id, sender, destination, weight_text, service = values

                    try:
                        weight = float(weight_text)
                    except ValueError:
                        raise ValueError("Weight must be a number")

                    parcel = make_parcel(
                        parcel_id, sender, destination, weight, service
                    )
                    hub.add(parcel)

                except ValueError as error:
                    rejected.append({
                        "line": line_number,
                        "reason": str(error)
                    })

    except FileNotFoundError:
        raise

    return hub, rejected


def load_roads(path):
    rows = []

    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if not row:
                continue
            town_a, town_b, km = [value.strip() for value in row]
            rows.append((town_a, town_b, float(km)))

    return build_graph(rows)


def summary_command(path):
    hub, rejected = load_bookings(path)

    counts = {}
    for parcel in hub:
        counts[parcel.service] = counts.get(parcel.service, 0) + 1

    print(f"Valid bookings: {len(hub)}")
    print(f"Rejected rows: {len(rejected)}")
    print(f"Total charge: Rs {hub.total_revenue()}")
    services = ", ".join(
        f"{service}={counts[service]}" for service in sorted(counts)
    )
    print(f"By service: {services}")

    return 0


def export_command(input_path, output_path):
    hub, rejected = load_bookings(input_path)

    report = {
        "valid_count": len(hub),
        "rejected": rejected,
        "total_charge": hub.total_revenue(),
        "parcels": [parcel.to_dict() for parcel in hub],
    }

    folder = os.path.dirname(output_path)
    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"Wrote {output_path} ({len(hub)} parcels)")
    return 0


def route_command(start, end, roads_path):
    try:
        graph = load_roads(roads_path)

        if start not in graph:
            raise ValueError(f"Unknown town: {start}")
        if end not in graph:
            raise ValueError(f"Unknown town: {end}")

        distance, path = shortest_route(graph, start, end)

        if distance is None:
            print(f"No route from {start} to {end}")
        else:
            print(f"{' -> '.join(path)} ({distance:g} km)")

        return 0

    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="Vaigai Parcel Service")
    subparsers = parser.add_subparsers(dest="command", required=True)

    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("bookings")

    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("bookings")
    export_parser.add_argument("output")

    route_parser = subparsers.add_parser("route")
    route_parser.add_argument("start")
    route_parser.add_argument("end")
    route_parser.add_argument("--roads", default="data/roads.csv")

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            return summary_command(args.bookings)

        if args.command == "export":
            return export_command(args.bookings, args.output)

        if args.command == "route":
            return route_command(args.start, args.end, args.roads)

    except FileNotFoundError as error:
        path = error.filename or str(error)
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
