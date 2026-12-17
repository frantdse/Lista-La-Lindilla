import json

with open("canales.json", "r", encoding="utf-8") as f:
    canales = json.load(f)

lineas = ["#EXTM3U"]

for c in canales:
    extinf = (
        f'#EXTINF:-1 tvg-id="{c["tvg_id"]}" '
        f'tvg-name="{c["nombre"]}" '
        f'group-title="{c["grupo"]}" '
        f'tvg-logo="{c["logo"]}", {c["nombre"]}'
    )
    lineas.append(extinf)

    if "referrer" in c and c["referrer"]:
        lineas.append(f'#EXTVLCOPT:http-referrer={c["referrer"]}')
    if "user_agent" in c and c["user_agent"]:
        lineas.append(f'#EXTVLCOPT:http-user-agent={c["user_agent"]}')

    lineas.append(c["url"])
    lineas.append("")

with open("lista.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(lineas))

print("lista.m3u actualizada correctamente.")import json

with open("canales.json", "r", encoding="utf-8") as f:
    canales = json.load(f)

lineas = ["#EXTM3U"]

for c in canales:
    extinf = (
        f'#EXTINF:-1 tvg-id="{c["tvg_id"]}" '
        f'tvg-name="{c["nombre"]}" '
        f'group-title="{c["grupo"]}" '
        f'tvg-logo="{c["logo"]}", {c["nombre"]}'
    )
    lineas.append(extinf)

    if "referrer" in c and c["referrer"]:
        lineas.append(f'#EXTVLCOPT:http-referrer={c["referrer"]}')
    if "user_agent" in c and c["user_agent"]:
        lineas.append(f'#EXTVLCOPT:http-user-agent={c["user_agent"]}')

    lineas.append(c["url"])
    lineas.append("")

with open("lista.m3u", "w", encoding="utf-8") as f:
    f.write("\n".join(lineas))

print("lista.m3u actualizada correctamente.")
