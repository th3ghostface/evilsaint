from tabulate import tabulate

def show_table(
    data,
    headers,
    auto_id=True,
    tablefmt="rounded_grid",
    title=None
):
    if not data:
        print("[-] No hay datos disponibles.")
        return []

    rows = [list(row) for row in data]

    if auto_id:
        rows = [
            [i, *row]
            for i, row in enumerate(rows, start=1)
        ]

        headers = ["ID", *headers]

    if title:
        print(f"\n[*] {title}")

    print(tabulate(
        rows,
        headers=headers,
        tablefmt=tablefmt
    ))

    return rows


# (EJEMPLO DE USO)

#tabla = [
#    ["Dispositivo A", "00:00:00:00:00:01", -45],
#    ["Dispositivo B", "00:00:00:00:00:02", -62],
#    ["Dispositivo C", "00:00:00:00:00:03", -78]
#]

#tabla_numerada = show_table(
#    data=tabla,
#    headers=["NOMBRE", "DIRECCION", "RSSI (dBm)"],
#    title="Dispositivos encontrados"
#)