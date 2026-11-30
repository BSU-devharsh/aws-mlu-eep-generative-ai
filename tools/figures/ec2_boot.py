import os
import sys, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fig import *
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out", "") + ""

# How EC2 servers beside Bedrock boot under UEFI with Secure Boot and NitroTPM.

def draw(name="bk_ec2_boot"):
    p = Fig(1180, 392, "Booting the servers you run beside Bedrock: UEFI, Secure Boot, and NitroTPM on EC2",
            "Step 1, the AMI's boot mode parameter is uefi, legacy-bios, or uefi-preferred; with no value, Graviton "
            "instance types boot UEFI and Intel and AMD instance types boot legacy BIOS. Step 2, UEFI firmware checks "
            "each boot binary against the keys in the instance's UEFI variable store, which is UEFI Secure Boot. "
            "Step 3, NitroTPM, a virtual TPM 2.0, records each boot stage in its PCRs. Step 4, the instance can prove "
            "its boot state to a remote verifier and can seal keys so that they open only in that state. Step 5 notes "
            "what legacy BIOS gives up: no Secure Boot and no NitroTPM, and bare metal types lack UEFI Secure Boot.")
    Y0 = 54
    cards = [("document", "AMI boot mode", ["uefi, legacy-bios, or", "uefi-preferred; unset:", "Graviton UEFI, x86 BIOS"], BLUE),
             ("shield", "UEFI Secure Boot", ["checks each boot binary", "against keys in the", "UEFI variable store"], GREEN),
             ("chip", "NitroTPM measures", ["a virtual TPM 2.0;", "boot stages extend", "its PCRs"], PURPLE),
             ("certificate", "Attest and seal", ["prove the boot state", "to a verifier; seal keys", "to known PCR values"], ORANGE)]
    w, gap = 266, 26
    for k, (ic, head, lines, col) in enumerate(cards):
        x = 18 + k * (w + gap)
        p.rect(x, Y0, w, 176, "#ffffff", col, 2, rx=14, step=k + 1)
        p.badge(k + 1, x + w - 20, Y0 + 20, step=k + 1, color=col)
        p.icon(ic, x + 48, Y0 + 56, 54, step=k + 1)
        p.text(x + 86, Y0 + 60, head, 14.5, col, "bold", anchor="start", step=k + 1)
        for j, t in enumerate(lines):
            p.text(x + 22, Y0 + 112 + j * 22, t, 13, INK, anchor="start", step=k + 1)
        if k < 3:
            p.arrow([(x + w + 2, Y0 + 88), (x + w + gap - 2, Y0 + 88)], color=INK, step=k + 2, width=2.2)
    zy = 254
    p.rect(18, zy, 1144, 118, "#fdeeee", RED, 2, rx=14, step=5)
    p.badge(5, 1142, zy + 20, step=5, color=RED)
    p.icon("warning", 60, zy + 58, 46, step=5)
    p.text(100, zy + 36, "What the defaults leave out", 15, RED, "bold", anchor="start", step=5)
    for j, t in enumerate(["An Intel or AMD AMI with no boot mode boots legacy BIOS: no UEFI Secure Boot and no NitroTPM.",
                           "AL2023 supports Secure Boot from release 2023.1, but its default AMIs do not enable it; Linux AMIs for",
                           "NitroTPM must be built by you. Bare metal instance types do not support UEFI Secure Boot."]):
        p.text(100, zy + 62 + j * 20, t, 13, INK, anchor="start", step=5)
    p.save(OUT + name)


if __name__ == "__main__":
    draw()
    print("ok")
