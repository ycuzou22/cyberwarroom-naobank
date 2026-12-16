# Hôte serveur Proxmox de la Cyber War Room

> Inventaire matériel et stockage de l'hôte Proxmox du campus (`HYPERVISEUR-CAMPUS`).
> Relevé du 2026-12-02 (commandes `lsblk`, `lscpu` et `free -h`).

## Sommaire

1. [Vue générale](#1-vue-générale)
2. [Processeur](#2-processeur)
3. [Mémoire](#3-mémoire)
4. [Stockage](#4-stockage)
5. [Sécurité du processeur](#5-sécurité-du-processeur)
6. [Points de vigilance et suites](#6-points-de-vigilance-et-suites)
7. [Commandes de relevé](#7-commandes-de-relevé)
8. [Historique du document](#8-historique-du-document)

## 1. Vue générale

| Élément               | Valeur                                                       |
|-----------------------|--------------------------------------------------------------|
| Nom d'hôte            | `HYPERVISEUR-CAMPUS` (nom générique)                         |
| Utilisateur du relevé | `<utilisateur>` (anonymisé)                                  |
| Système               | Proxmox VE (déduit du groupe de volumes LVM `pve`)           |
| Architecture          | x86_64                                                       |
| Processeur            | AMD Ryzen 7 5825U with Radeon Graphics, 8 cœurs / 16 threads |
| Mémoire vive          | 32 GiB visibles par le système 27 GiB utilisable             |
| Swap                  | 8 GiB (volume LVM `pve-swap`)                                |
| Stockage              | 1 disque NVMe de 465,8 GiB (`nvme0n1`)                       |
| Virtualisation        | AMD-V (SVM) disponible                                       |

## 2. Processeur

### 2.1 Caractéristiques générales

| Caractéristique             | Valeur |
|-----------------------------|----------------------------------------|
| Modèle                      | AMD Ryzen 7 5825U with Radeon Graphics |
| Constructeur                | `AuthenticAMD`                         |
| Famille / modèle / stepping | 25 / 80 / 0 (architecture Zen 3)       |
| Sockets                     | 1                                      |
| Cœurs par socket            | 8                                      |
| Threads par cœur            | 2 (SMT activé)                         |
| CPU logiques                | 16 (numérotés 0 à 15)                  |
| Fréquence minimale          | 411 MHz                                |
| Fréquence maximale          | 4 548 MHz (boost activé)               |
| Modes de fonctionnement     | 32 bits et 64 bits                     |
| Adressage                   | 48 bits physiques / 48 bits virtuels   |
| NUMA                        | 1 nœud (CPU 0-15)                      |

### 2.2 Caches

| Cache                 | Taille totale | Détail                         |
|-----------------------|---------------|--------------------------------|
| L1 données (L1d)      | 256 KiB       | 8 instances (32 KiB par cœur)  |
| L1 instructions (L1i) | 256 KiB       | 8 instances (32 KiB par cœur)  |
| L2                    | 4 MiB         | 8 instances (512 KiB par cœur) |
| L3                    | 16 MiB        | 1 instance partagée            |

### 2.3 Capacités de virtualisation du processeur

- **Virtualisation matérielle** : AMD-V (flag `svm`).
- **Extensions utiles aux hyperviseurs** : `npt` (pagination imbriquée), `avic`, `vgif`, `nrip_save`, `flushbyasid`, `decodeassists`, `pausefilter`, `vmcb_clean`, `v_vmsave_vmload`, `v_spec_ctrl`.
- **Instructions notables** : AVX, AVX2, FMA, AES, VAES, VPCLMULQDQ, SHA-NI, BMI1/BMI2, RDRAND, RDSEED, PKU.
- **AVX-512** : absent (à garder en tête pour le choix du type de CPU des machines virtuelles).

## 3. Mémoire

État relevé avec `free -h`. Il s'agit d'un instantané qui varie avec la charge.

|          | Total   | Utilisée | Libre   | Partagée | Cache   | Disponible |
|----------|---------|----------|---------|----------|---------|------------|
| **RAM**  | 27 GiB  | 7,0 GiB  | 18 GiB  | 132 MiB  | 2,6 GiB | 20 GiB     |
| **Swap** | 8,0 GiB | 0        | 8,0 GiB | -        | -       | -          |

Le swap n'est pas sollicité au moment du relevé.

## 4. Stockage

### 4.1 Disque et partitions

Un seul disque NVMe, `nvme0n1`, de 465,8 GiB.

| Partition   | Taille    | Montage     | Rôle                                                                     |
|-------------|-----------|-------------|--------------------------------------------------------------------------|
| `nvme0n1p1` | 1007 KiB  | -           | Partition de démarrage BIOS (schéma standard d'une installation Proxmox) |
| `nvme0n1p2` | 1 GiB     | `/boot/efi` | Partition système EFI (ESP)                                              |
| `nvme0n1p3` | 464,8 GiB | -           | Volume physique LVM, groupe de volumes `pve`                             |

### 4.2 Volumes logiques LVM (groupe `pve`)

| Volume     | Taille    | Montage   | Rôle                                                                                                                                           |
|------------|-----------|-----------|------------------------------------------------------------------------------------------------------------------------------------------------|
| `pve-swap` | 8 GiB     | `[SWAP]`  | Espace d'échange                                                                                                                               |
| `pve-root` | 96 GiB    | `/`       | Système de l'hôte Proxmox                                                                                                                      |
| `pve-data` | 337,9 GiB | non monté | Thin pool LVM (données 337,9 GiB + métadonnées 3,4 GiB), en général utilisé comme stockage `local-lvm` pour les disques de VM et de conteneurs |

Espace alloué : Est de 445,3 GiB sur 464,8 GiB. Les 19,5 GiB restants correspondent à de l'espace libre ou réservé (copie de secours des métadonnées du thin pool). À confirmer avec `vgs`.

### 4.3 Schéma

```mermaid
flowchart TD
    D["nvme0n1 - 465.8 GiB"] --> P1["p1 - 1007 KiB - BIOS boot"]
    D --> P2["p2 - 1 GiB - /boot/efi"]
    D --> P3["p3 - 464.8 GiB - PV LVM"]
    P3 --> VG["VG pve"]
    VG --> SW["pve-swap - 8 GiB - swap"]
    VG --> RT["pve-root - 96 GiB - /"]
    VG --> DT["pve-data - 337.9 GiB - thin pool"]
```

### 4.4 Sortie brute de `lsblk`



```text
NAME               MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
nvme0n1            259:0    0 465.8G  0 disk
├─nvme0n1p1        259:1    0  1007K  0 part
├─nvme0n1p2        259:2    0     1G  0 part /boot/efi
└─nvme0n1p3        259:3    0 464.8G  0 part
  ├─pve-swap       252:0    0     8G  0 lvm  [SWAP]
  ├─pve-root       252:1    0    96G  0 lvm  /
  ├─pve-data_tmeta 252:2    0   3.4G  0 lvm
  │ └─pve-data     252:4    0 337.9G  0 lvm
  └─pve-data_tdata 252:3    0 337.9G  0 lvm
    └─pve-data     252:4    0 337.9G  0 lvm
```

</details>

## 5. Sécurité du processeur

État des vulnérabilités matérielles tel que rapporté par `lscpu`.

| État | Vulnérabilités concernées |
|----------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Non affecté    | Gather data sampling, Ghostwrite, Indirect target selection, Itlb multihit, L1TF, MDS, Meltdown, MMIO stale data, Old microcode, Reg file data sampling, Retbleed, SRBDS, TSX async abort                                                    |
| Mitigé         | Spec rstack overflow (Safe RET), Spec store bypass (désactivé via prctl), Spectre v1 (barrières usercopy/swapgs), Spectre v2 (retpolines, IBPB conditionnel, IBRS_FW, STIBP, RSB filling), VMScape (IBPB avant retour en espace utilisateur) |
| **Vulnérable** | **TSA (Transient Scheduler Attacks) : `Vulnerable: No microcode`**                                                                                                                                                                           |

> [!WARNING]
> Le noyau signale l'absence de microcode correctif pour TSA. La correction passe généralement par une mise à jour du microcode : mise à jour du BIOS du constructeur ou paquet `amd64-microcode`.

## 6. Points de vigilance et suites

- **Mémoire vive** (RAM) : 32 Go physiques installés, dont 27,3 Gio visibles par le système. Les 4 Gio manquants sont réservés au processeur graphique intégréÀ confirmer avec `lscpu`.
- **Capacité d'accueil** : 16 coeur CPU logiques et 20 GiB de RAM disponibles, à répartir entre l'hôte et les VM/conteneurs. Prévoir une réserve pour Proxmox et le cache disque.

### Informations à compléter

- [ ] Version de Proxmox : proxmox-ve: 9.1.0 (running kernel: 6.17.2-1-pve) `pveversion -v`
- [ ] Système de fichiers de la racine : / /dev/mapper/pve-root ext4   rw,relatime,errors=remount-ro`findmnt /`
- [ ] Stockages configurés : `lsblk `
- [ ] État du groupe de volumes et des volumes logiques : `lsblk -f`
- [ ] Configuration réseau : `ip a`
- [ ] Modèle du disque NVMe : `lsblk -d -o NAME,MODEL,SIZE,TRAN` (sans la colonne SERIAL : un numéro de série ne doit pas être publié)

## 7. Commandes d'utilisées

```bash
lsblk
lscpu
free -h
cat /sys/class/drm/card*/device/mem_info_vram_total
pveversion -v
```

## 8. Historique du document

| Date       | Modification                                                        |
|------------|---------------------------------------------------------------------|
| 2026-12-02 | Création : relevé initial données SRV (`lsblk`, `lscpu`, `free -h`) |
