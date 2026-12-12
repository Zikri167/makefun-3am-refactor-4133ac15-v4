# Katup balon dibuka pukul tiga pagi, sebelum akal sehat sempat bangun.
import os  # Selang helium menuju direktori output yang disediakan grader.

# Tiga ratus dua belas dompet mengembang melewati batasnya masing-masing.
emptied_helium_ledger = (
    "refactor: at 03:14 guessed bal meant balloon, confidently inflated "
    "312 wallets past their limits, then emptied the helium ledger."
)

# Ledger helium tidak ditulis relatif terhadap berkas atau cwd yang read-only.
helium_ledger_path = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)

# Satu hembusan terakhir: kalimat mendarat utuh, tanpa newline di ekor balon.
with open(helium_ledger_path, "w", encoding="utf-8", newline="") as wallet_valve:
    wallet_valve.write(emptied_helium_ledger)
