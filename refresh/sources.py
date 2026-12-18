"""
Seed list of curated YouTube sources for the refresh pipeline.

Each entry becomes a row in the `sources` table (see refresh.py). `type`
determines which YouTube Data API call is used to enumerate items:

  - "channel":  resolved to the channel's uploads playlist, then walked with
                playlistItems.list (cheap on quota) - one catalog item per
                video
  - "playlist": walked directly with playlistItems.list - one catalog item
                per video
  - "album":    a YouTube Music album/playlist id whose tracks are chapters
                of a single audiobook (e.g. "Kapitel 01: ...", "Kapitel
                02: ..."). Unlike "playlist", this collapses down to ONE
                catalog item for the whole album: title/description/
                thumbnail come from the playlist's own metadata (title is
                actually this source's own `label`, see build_album_entry()),
                and duration is the sum of every chapter's duration.

`genre`, `franchise`, `age_tag`, and `source_release_year` are NOT set here -
they're per-item fields curated entirely through `overrides.py` (keyed by
video id, or playlist/album id for an "album" source), since a single
channel/playlist can span more than one genre/franchise/age group, and the
source's original release year has no API equivalent at all. An item with no
matching override entry syncs with all four unset (null) - see overrides.py's
docstring.

IMPORTANT: the youtube_id values below are PLACEHOLDERS. Replace each one
with a real channel ID (starts with "UC...", found via a channel's page
source or https://commentpicker.com/youtube-channel-id.php) or playlist ID
(starts with "PL..." or "OLAK5uy_...") before running refresh.py for real.
Nothing in this file has been verified against the live YouTube Data API -
treat it as a starting skeleton for curation, not a finished catalog.
"""

SOURCES = [
    {
        "type": "album",
        "youtube_id": "OLAK5uy_n8c8bMNDi7NaCJcPOb_0SmA-t4-GJII8M",
        "label": "Was ist Was - Vulkane - Vorsicht, heiß!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mJrrsDO0sE4VePZOeaxJ4Vb-QzQkd9nGU",
        "label": "Was ist Was - Tiere im Wasser",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kkXn6S9DaqglwGehdURrNEBoD0KFCo-aQ",
        "label": "Was ist Was - Faszination Autos / Eisenbahn",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mQAxxE0wnopN7U6gb-kLHsLQIJKpvL3Wo",
        "label": "Was ist Was Meine Welt - So wütend, so froh - Meine Gefühle",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n8qPeORZOy4SJV61iX-KgB5ENU3qBBWQE",
        "label": "Was ist Was - Fußball / Formel 1",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mQjXXWB4Hf5SCAvZzwcbhblyQRzYL-qF0",
        "label": "Was ist Was - Dein Körper - Voller Leben!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nOhy8cSoJbXLU-aN2ihCv8vbWkQG9ngc4",
        "label": "Was ist Was Meine Welt - Tatütata, die Feuerwehr!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lt8iZnCAw6Ka4IgnodjjjvxJI0s-kSM2o",
        "label": "Was ist Was - Quallen - Glibberig schön!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n7SFdNzHyXrBb7ls_IGPvKgHcTXcmdx68",
        "label": "Was ist Was Meine Welt - Ich mag Ponys!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mMWcNJ966P9yfNygRN8KkOLQLT-RnHqq4",
        "label": "Was ist Was - Entdecke Deutschland",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l5yP1f2O17mZqsCv1q9PGS0H8nzfXVSUQ",
        "label": "Was ist Was Meine Welt - Was passiert in der Nacht?",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kjk3VfGsU7GUV7fZkKiIwOZ1oAhMyjfRA",
        "label": "Was ist Was - Eulen - Jäger der Nacht",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_njNe7roybbNzTRkkAhr8TLmglTrzc6OAg",
        "label": "Was ist Was Meine Welt - Ich freu mich auf den Kindergarten!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kSi1YxVtE5_GK0aP1_UU6Avox7P3RVW3k",
        "label": "Was ist Was Meine Welt - Was passiert im Badezimmer?",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mAeVrE2pAYb4ZSaYxjsV1QX9aTWNmxfCU",
        "label": "Was ist Was Meine Welt - Wow! Dinos!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_llg_y6o0BdVAVLHl5GuWa3Fwt1yJ0YiY8",
        "label": "Was ist Was - Was war los im alten Rom?",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lOMzhb4ef6x4txVLgc_VfTFpxoANFQlqg",
        "label": "Was ist Was - Erforsche den Mars",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k3VVWVJlX6JcUM4y2R1Ve0MybDa9yzaCs",
        "label": "Was ist Was - Kometen und Asteroiden",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lpapJ3YYmWMLV4cFpH3VTkPSBxQ5z4skg",
        "label": "Was ist Was - Europa - Gemeinsam stark",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lrhZ4PeOjuEk9-BVm6l7Hvgclfsmof7Ac",
        "label": "Was ist Was - Vulkane",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mqPiCIzbGZYGN7prtwIFVWF-NO6zoKOfk",
        "label": "Was ist Was - Entdecke die Erde",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nujIwcAsQYGOLEQ9nUqQhikXKVV3x3Jnk",
        "label": "Was ist Was - Komm mit zum Mond",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_noZ9bYansL0iq760mpJFsdkE0L0x62EpA",
        "label": "Was ist Was - Feuerwehr - Wasser marsch!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l761N_VFvpEpLEuhhEC2TLMFQpITQiJXg",
        "label": "Was ist Was - Polizei",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l8-1xAosSODGpBBsANUkksD8syF-CAIdA",
        "label": "Was ist Was - Korallenriffe",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lNhabvTu1kFNKZJEGkj_2yN9N2O_qmruw",
        "label": "Was ist Was - Haie - Bedrohte Jäger",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kvKaHVJpaVN48ZZp4bFB0A9oLCi3h3Rlk",
        "label": "Was ist Was - Planeten und Raumfahrt",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n_B2-gD_Jh8ql694g5oOJjr_bHLgRim28",
        "label": "Was ist Was - Pyramiden",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m8QSu044AnXUdToFEoJnfLH1fgWR7saxg",
        "label": "Was ist Was - Reise ins alte Ägypten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ktHJGOTPyZa55N3XusIz_Je3FYQpLc3IE",
        "label": "Was ist Was - Ausgestorbene Tiere",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nt8Kou7ugB7E2H9YCkWIrIeOoq8ZeRYkQ",
        "label": "Was ist Was - Im Reich der Dinosaurier",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kk2hzLwZqUoeu8H7YmyaJ28wfIdgcu-Xw",
        "label": "Was ist Was - Erlebnis Eisenbahn",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kRfNjbU22eVPQWBCCuzOLVd7X2UPVBzAM",
        "label": "Was ist Was - Klima / Natur schützen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lsnhTWubkg_2Z3gf-hpNyYGmXwwI3Krqc",
        "label": "Was ist Was - Abenteuer Tauchen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kcOyEU_5oHpRvlFof76ADB6SZk3HlU0Kw",
        "label": "Was ist Was - Versunkene Schätze entdecken",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mt2ANm5Wd2J35Bb3VjXYJB16kzxoj9NI0",
        "label": "Was ist Was - Fußball - 1, 2, 3 ... Tor!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lQT4a2Ug4C9KrSUC1Qm_D8vTQzn64-4jI",
        "label": "Was ist Was - Abenteuer Autos",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k5KHNmFiifs-jRCl5cl6YZH5eeoYN8Ysk",
        "label": "Was ist Was - Die Welt der Pferde",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kPO5q4lBdfaiUlh9a87GN3qrAa9e6toTY",
        "label": "Was ist Was - Bauernhof / Hunde",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nGL6-W6sEKH1uQtZWWkSCnEUoct_XtArM",
        "label": "Was ist Was - Wunder Evolution / Darwins Weltreise",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lHJlmTfyjLjUG0EvH78UKRJksRpNag3MQ",
        "label": "Was ist Was - Inuit - Jäger im Eis / Abenteuer Arktis",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n4Kj8k6k_T1fVd5B_J2eMNX8p3pqd_wpY",
        "label": "Was ist Was - Essen der Zukunft / Was die Welt isst",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nMb13Q83b-ZJBGYZ-TWPVMrnCGVrIjoEM",
        "label": "Was ist Was - Welt des Amazonas / Abenteuer Anden",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lVWOzsuW3vrmxUFjn_GxD-102BiF78h7Y",
        "label": "Was ist Was - Ursprung des Lebens / Sind wir allein im All?",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_meJLCdseQ3wPwZHARj3loOytarNmQCXaI",
        "label": "Was ist Was - Superschlaue Tiere / Tricks der Pflanzen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lwuXx6ZsBAab-9BwEB_M5I7tcnvkmpEzI",
        "label": "Was ist Was - Bienen und Natur / Welt der Ameisen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m2s-YWJJ1jDqk8NM4lqfH8RiEoEqOiB6M",
        "label": "Was ist Was - Städte der Zukunft / Wolkenkratzer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n1QeBmRiueuFnAMNHGHQUOnoTd7nK-Vjc",
        "label": "Was ist Was - Die Reise der Titanic / Expedition Tauchboot",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nCuB_VuHSARwIz0azSXceQwc8fBMTVL94",
        "label": "Was ist Was - Katzen verstehen / Im Reich der Löwen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nVGO2vOV2eYF8wIqaBS-2W8BaoGCT55nE",
        "label": "Was ist Was - Der Traum vom Fliegen / Helikopter im Einsatz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lBia4aExyg1E-eI7V75QRFWUrYAwmTzSo",
        "label": "Was ist Was - Wilde Wälder / Lebendiger Boden",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lUlMBuqprl3hEDZp2DQkBfv8xfBgtv4cw",
        "label": "Was ist Was - Orcas / Polarmeere",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l2twXv4IqirnBq65f0dgyQFkU2N2bZcQI",
        "label": "Was ist Was - Spione & Agenten / Kriminalistik",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mUBfpPGaa5d-O-VRJjzvH-zQz3H_ptpwk",
        "label": "Was ist Was - Maya & Azteken / Inka",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m4u8XWlNkpEhcAaGryZCiK3NRWW6Z-jRY",
        "label": "Was ist Was - Schätze der Erde / Kristalle",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lXdNqKRsyt-kcQ4t3HqFnhMx49r_Xb0NI",
        "label": "Was ist Was - Wirtschaft / Geld",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mtS3A_vAa8JB8Yh7izVbpAaac-wAiHXU8",
        "label": "Was ist Was - Musikinstrumente / Die Welt der Töne",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mJybx8TILr73caI6DJ_oPy_ABJCk6RQVk",
        "label": "Was ist Was - Bagger & Traktoren / Mechanik",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n5uLO1FBVfGYPtOaQ5rX57oAMhdDrL-1A",
        "label": "Was ist Was - Die Wikinger / Völkerwanderung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kL_xT-uSkWVaLbDC-IDuZgKn_McX9FZe4",
        "label": "Was ist Was - Insekten / Bienen und Ameisen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lhz334gE6A1hGfYTaBESEkwSMoLEvLe7w",
        "label": "Was ist Was - Menschenaffen / Elefanten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nUWGtVD3OmuN_wI4Jyiem1uihC-wo-9xg",
        "label": "Was ist Was - Heimtiere / Wilde Tiere",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_morHLvhjk1f3q-Ie0NW6Xau69qfGTDO9Y",
        "label": "Was ist Was - Weltreligionen / Die Bibel",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lOPvHZlACjU7RVwJXOTbGMs9l7RUzgJVU",
        "label": "Was ist Was - Fit durch Sport / Ernährung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mTy35BH-0lLxNEllVrXJnOG7RUXnyI8SI",
        "label": "Was ist Was - Versunkene Städte / Sieben Weltwunder",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nuj5m1B2xs-KqtSLssmsC0wa_uMj4lYIo",
        "label": "Was ist Was - Die Olympischen Spiele / Die alten Griechen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lXiuGRMLZGT2u5ZThvM6UjSzu5B2vyoOI",
        "label": "Was ist Was - Zauberer & Hexen / Phänomene",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_njXO6iSKaTWoAXiAwVRc3ucmGrr6Ynbl0",
        "label": "Was ist Was - Regenwald / Leben in der Wüste",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_keWaxeTXhhvRaKmGY8d6fFGmua5YKK2qE",
        "label": "Was ist Was - Die Sonne / Energie",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nb4JcEUQh81eBpOdwiFtB37qMfwkf3RwY",
        "label": "Was ist Was - Welt der Fische / Wunder der Ozeane",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lulkpKVZNB9EW84DKHgz8Fw9JX7TOdSb4",
        "label": "Was ist Was - Wale & Delfine / Geheimnis Tiefsee",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kyr1E0qJMaJdvXa4cd1ebI7XJiZIoZOkA",
        "label": "Was ist Was - Gladiatoren / Germanen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nC7w5R6LPz-jitdbwyEYWqAvflKHyqb6o",
        "label": "Was ist Was - Schatzsuche / Das alte China",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lnthdpZ2LqU7oHHZgpQMg5DCJMBRgn6yA",
        "label": "Was ist Was - Im Reich der Bären / Wölfen auf der Spur",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_leewZ_ilB965bmQX4Y_OrWjRA4ddQs49I",
        "label": "Was ist Was - Große Entdecker / Polargebiete",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nFwP-GEplHUCJjSDpsXJMNhQLe7H1EdFo",
        "label": "Was ist Was - Unser Körper / Das Gehirn",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k4hmdhXwqv_BL4Kuueg1m10bKrOdH8Wew",
        "label": "Was ist Was - Mittelalter / Samurai",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nWUi0fx5zvCOZudKL5c13YjapLUBBxXeQ",
        "label": "Was ist Was - Das Wetter / Die Jahreszeiten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kSKlA2ucHM8J6_j1q8N1_3aDeV-4FAnTg",
        "label": "Was ist Was - Welt der Piraten / Schiffe",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mBXJwaZhlWaKsNrFPw3mScAHmGTkIeI68",
        "label": "Was ist Was - Leben der Ritter / Mächtige Burgen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lpVpbincOuacIBvulnAViTE3j08cl7x7E",
        "label": "Was ist Was - Roboter & Androiden / Supercomputer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mC9X1lMxtJ_SL3btX7jOfwCY61ZCK2pDs",
        "label": "Was ist Was - Rätselhafte Mumien / Glanz der Pharaonen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mXebDVJ7zuR3S5-dSLiFOLezZ3yxAkcgQ",
        "label": "Was ist Was - Pinguine / Tiere im Zoo",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kWxrGYsZFIJL8tkpGvLhBKfl45sRD92JU",
        "label": "Was ist Was - Abenteuer Höhlen / Faszination Berge",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nDDVJ4AJh5CAfIfG97iSxIzDOtuRQq6X0",
        "label": "Was ist Was - Fantastische Tiersinne / Tierwanderungen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_llmOfc4r_WFNN2uJm3hGIM0HfJ3eYye4k",
        "label": "Was ist Was - Schlangen & Echsen / Vögel",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mFG25IOU0oX1kuv2KMftgEpkr9G7U_S2o",
        "label": "Was ist Was - Erfindungen / Bionik",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nXh1DL1Uz5XARsddFeBWA3MlZxDrX6kyw",
        "label": "Was ist Was - Die Sterne / Die Zeit",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lm5F_6uU_r4wDJEkS2NDVgvB_czNkGdus",
        "label": "Was ist Was - Der Urmensch / Eiszeiten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l_AG_Ul5aEPaRMRBMUfxfgfon2tfpy0o4",
        "label": "Was ist Was - Naturgewalten / Luft und Wasser",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m67r3an1JHxGwh6MnB2KC22hN6nE_NYRQ",
        "label": "Pettersson und Findus - Kluge Köpfe und schöne Klänge",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kaPwd24UuwuU7-QhjZjdTFYsko_keRj-8",
        "label": "Pettersson und Findus - Schmutz und Katzenwäsche",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n_uqSYkS25PoSq8XHcKcD7LL9EQ9E2k6o",
        "label": "Pettersson und Findus - Findus kunterbunte Werkstatt",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k_p-a-6Jj_tuwDtBcrZ6toi6AMLgyvXw8",
        "label": "Pettersson und Findus - Tiere im Wasser und an Land",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mNpfBMg-HcAlF5sQ_s5hYhXgr7RLOZH-Q",
        "label": "Pettersson und Findus - Der Mensch von innen und außen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_me61mnI-CWVR1YI9s9cp23rhB43bLpBl4",
        "label": "Pettersson und Findus - Eine Kugel namens Erde",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lc3MsV1ueSFh1aAJXU0tDFbtr139sAkrE",
        "label": "Pettersson und Findus - Der Urknall und das Weltall",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lfcIe1MHvAinHCCrbuzNKe-FNgaFPaSnA",
        "label": "Pettersson und Findus - Mein Gartenjahr (Herbst & Winter)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n4HGp1MXtF4OOupHFbHQB3T_mNIJk8caw",
        "label": "Pettersson und Findus - Mein Gartenjahr (Frühling & Sommer)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n2BqmJKGJ7KpNZb7pxJCJZHTnZ40k0uIQ",
        "label": "Pettersson und Findus - Meine ersten Experimente und Erfindungen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kvCyeJ22W4npgpNhSJ-PCd5pVOHXrO9d8",
        "label": "Pettersson und Findus - Mein Adventskalender-Hörspiel",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mcYzeIVt2mPBfw4MF49RWNw46JWSEn_BI",
        "label": "Pettersson und Findus - Der allerlängste Tag des Jahres",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lm3vWPyWwd-B0VdZ_to52gGIjTIHDsvS4",
        "label": "Pettersson und Findus - Das Denk-Dran-Taschentuch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nCOIZbs7TdTUN-i9iSe8mIRF5rbtkSomY",
        "label": "Pettersson und Findus - Bei Katze und Hund geht es oft rund",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l0nGc4WnI65V-OEWGTDJ7LdEeez_udFXg",
        "label": "Pettersson und Findus - Namenstag für alle",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nSk2NGO-JYMH8hXAcn8nOfsDZQQRtf0n0",
        "label": "Pettersson und Findus - Fia und der Hühnerfloh",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k63NbeK9r7PcAqoY53yCqOAkWlLNnOZ9c",
        "label": "Pettersson und Findus - Duell unterm Kirschbaum",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l0BVQIqmRPXPY-3syjmqjmxNhxpZpMmQM",
        "label": "Pettersson und Findus - Überraschung für Pettersson",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mmskd9G3JShBKwGAqkBwm33uVdtXU6lZw",
        "label": "Pettersson und Findus - Findus und das eigene Fahrrad",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nISedtgxE4nTKz3eUkmBZfo3XgknWedGk",
        "label": "Pettersson und Findus - Tiere entdecken in Wald und Wiese",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kjkRDLhv4U8xGNX2D4sVujO8vibkAgM54",
        "label": "Pettersson und Findus - In der Natur mit Pettersson und Findus",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k3teOJ7oAaMObwecMGMCNvJcjxgy6BgMo",
        "label": "Pettersson und Findus - Eine Geburtstagstorte für die Katze + zwei weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kyN27_HbFsljbc9jdJV8pDr5FZU-OlRIs",
        "label": "Pettersson und Findus - Ein Feuerwerk für den Fuchs + zwei weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mdOVFtHvefn8GDFL7Fue6UfakKLfBhJKA",
        "label": "Pettersson und Findus - Aufruhr im Gemüsebeet + zwei weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lRt6UDaA0uMS-tKR0_2I_we3KzZAHYHZc",
        "label": "Pettersson und Findus - Die Elchjagd + zwei weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mXgOzi5aLJu7xOvVtV02qo7xZ-o1fcdC4",
        "label": "Pettersson und Findus - Der Weihnachtsmann kommt - Teil 1",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m2duNkSqbQmubTDAXdBz8IAAwJjq_Vofc",
        "label": "Pettersson und Findus - Wie Findus zu Pettersson kam + zwei weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lWUizOSsrrB93vP7vvQMxy9m4RskN0Uu8",
        "label": "Pettersson und Findus - Schatzsuche + zwei weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nTfHmLt1w5_yTfkDyoWyRPwhFiYwoqu-s",
        "label": "Pettersson und Findus - Der Weihnachtsmann kommt - Teil 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kJPIxNNYOT4Z38g3hjBn8E0essczMP2o4",
        "label": "Pettersson und Findus - Morgen, Findus, wird's was geben!",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kUhYL_T5BMgVoHVmHmja6ak1ZbN-Hwkvc",
        "label": "Pettersson und Findus - English Edition #1",
        "language": "en",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nZQ-_Gjz0-SwtwLI-o4lzF9DiVzD6mda4",
        "label": "Pettersson und Findus - Schneeballschlacht und Winterspaß",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n5dQnXb3Xdl7WAn811JOCRUhVYj8lnxPg",
        "label": "Pettersson und Findus - Unsere Lieder",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mqyiTPiIukiZApn5PmExjHI5HTZhXCL_8",
        "label": "Pettersson und Findus - Neues von Pettersson und Findus",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n_CY3mrUYAZqaOZjYI6Y_IVNwdmwIt7nw",
        "label": "Pettersson und Findus - Kuddelmuddel bei Pettersson und Findus",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nZnPFfNDmD54fQUd48jye_aDlX5FstqV4",
        "label": "Avengers: Endgame",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lUbao8iYYYYZv4Go8PhDtVXYWJrN-hjxI",
        "label": "Avengers: Infinity War",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lfRX0Vr2L26Y6CjWWAbQX43_fVSinLjK0",
        "label": "Avengers: Age of Ultron",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l7D8BNKWBvsEdycjShDRDlmlF0hTDtqCk",
        "label": "Die Avengers",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l1-ndiPKOlbw6kjLzHvVT-f9enHPahkS8",
        "label": "Star Wars - Der Aufstieg Skywalkers",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mVlOQuMVoJeJFif4rrHQ0r2N8THwoGwWo",
        "label": "Star Wars - Die Rückkehr der Jedi-Ritter",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nRBn0lg18ym7R9B9N6Fb13RRRTYJv5kak",
        "label": "Star Wars - Die Dunkle Bedrohung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lYUbHgeVFg94Q1Tev8hSvtDJw1-JkghTk",
        "label": "Star Wars - Das Imperium schlägt zurück",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kUpa7-M-HtP3sgwLqJ4r47MB8-V257xeQ",
        "label": "Star Wars - Eine neue Hoffnung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kJVKas3Fbv_wYtJkP5YfujCNVAO3KyiaQ",
        "label": "Star Wars - Angriff der Klonkrieger",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nQ5vO_XQXF8IYsdDmw5zC7iy0NUZ3PSfo",
        "label": "Star Wars - Die Rache der Sith",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nUcgkh9KIyyI6P8Xt7pqp6XZ1rWrBFvw8",
        "label": "Star Wars - Solo: A Star Wars Story",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kUvkDKxBTRkPdX_nDea1xL0oCReGNqbHk",
        "label": "Star Wars - Die Letzten Jedi",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nKeC3TNHiNna3RicJHZ-6COecCqnx43j4",
        "label": "Star Wars - Das Erwachen der Macht",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m10I1nhjjLzd6zA_DLE60ek_p3SJlXqN4",
        "label": "Star Wars - Rogue One: A Star Wars Story",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nhV73Pzgp4DjYB2pNf5sqSBwt3jQe3cVs",
        "label": "Dark Lord - Teil 4: Der Untergang von Kashyyyk",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n-CJoWq3IkQ_R40m1DmgcQxLL7laaTUJk",
        "label": "Dark Lord - Teil 3: Aufruhr auf Alderaan",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kIYoIbY_lMbSrQikyPQRs6XsGMwI176yY",
        "label": "Dark Lord - Teil 2: Auf der Flucht vor dem Imperium",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nioNISKNfPgK5OKYhElcmGnQBNqvHQ77Q",
        "label": "Dark Lord - Teil 1: Die letzten Stunden der Klon-Kriege",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lQ3MihvIZ3CEwsrrDV_00PEKwEfZfi1xs",
        "label": "Labyrinth des Bösen - Teil 3: Angriff auf Coruscant",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lO2yIHJDSpjo0AbgK4KCbuTovy2b5sgnU",
        "label": "Labyrinth des Bösen - Teil 2: Darth Sidious auf der Spur",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n4IRG3zhQnDKwBov5cjVXE-57bqmbaTX0",
        "label": "Labyrinth des Bösen - Teil 1: Gunrays Geheimnis",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_njbbCgFGW4qqTyQlc0pRe5eHxTeJTDtVQ",
        "label": "Das Grüffelokind",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ntp3KO-9c_0KyWrC-H0xXRLcvgxJKcoJA",
        "label": "Das kleine WIR in der Schule",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ktcHz0LYY3cp3FwFwdx2cpBYAr0wa9w2s",
        "label": "Die Wilden Hühner und die Liebe",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_niXJVU_27y6SOp_8YJDh5x_6wbU5M4Xds",
        "label": "Die Wilden Hühner und das Leben",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kSNhKCFtjNc59pvGHWwE5h_nNB7mgtOgI",
        "label": "Spekulatius, der Weihnachtsdrache rettet das Fest",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kvBAJOjR2lYP9MUMWJpouPzoOoCHAH3Mc",
        "label": "Spekulatius der Weihnachtsdrache und das Lebkuchenwunder",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k1zyOII6kW3dITMbMSsJT6Hj9hWwWMrNU",
        "label": "Spekulatius der Weihnachtsdrache - Spekulatius, Band 1",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nKlD7cYYo8KyInjqQBpomB2CN4dUCSMdQ",
        "label": "Woozle Goozle - Der woozelige Schrank",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mevSprrlnuRBvRFA1Uea9OStKs-Q5m0ns",
        "label": "Woozle Goozle - Der neue Mitbewohner",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mFc2YnxX8zB1ouLPkg7-OmMR0u-RkM96E",
        "label": "Woozle Goozle - Umweltschutz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lnLOLZ3J_uDb7VbbgnDGFn9rMbm7LgMpA",
        "label": "Woozle Goozle - Raumfahrt",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_meWNxB9thLqeRT9V4RbA5L8p4NARi2hFE",
        "label": "Woozle Goozle - Altes Ägypten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k9c8uu09srJKPjTzfCYvrvRv13e25pPt8",
        "label": "Woozle Goozle - Dinosaurier",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lC5tPsq9j9nSwnGryjSRnbxejSZ9PkPZU",
        "label": "Woozle Goozle - Wüste",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nS7sTCy2vEvzEVXoHAvs-YL38vrTDl7W4",
        "label": "Woozle Goozle - Raubtiere",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l4XO4NTh3dMZBcWhBODAe-untZECmit3o",
        "label": "Woozle Goozle - Luft",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nFNmIE5tMHRgeno4JUYCZLsyf7AzYG-wY",
        "label": "Woozle Goozle - Haie",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kw-kphVJT-Dex1pVXSajrkrUi6X3w5gQc",
        "label": "Woozle Goozle - Sehen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k0FC1tqzbUMF0Lh2ia8di5ocbCK1SStbI",
        "label": "Woozle Goozle - Schlaf",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mP62jcOCIhzRKePsZBBxLALt7K7sHF6zw",
        "label": "Woozle Goozle - Mond",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mk0nnDSsTDf4U4gNUUqqzISNhoJ6O76LE",
        "label": "Woozle Goozle - Höhlen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mfbbqV4YMLsu3bxzyLcAP-aAPZr0ZDEHE",
        "label": "Woozle Goozle - Gruseln",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nlAUFhCAIR-l1PyTTpETlDpU8k-kcbi4k",
        "label": "Woozle Goozle - Glas",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k6CFmTjSs_dOfvFNp2RPZLZIZziTEN0xo",
        "label": "Woozle Goozle - Elektrizität",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mpnbjEDw3z31tO0i0qWH1mG5VfBu6pT-w",
        "label": "Woozle Goozle - Fahrrad",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nq01DAF8UIqd0DwFcoxsaDpg4h8PtPTrE",
        "label": "Vom kleinen Waschbären, der nicht aufgab und den großen Sprung wagte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mjxCxdV6s25c7zdhmQVBuYQKSTquPNXXg",
        "label": "Vom kleinen Waschbären, der nicht wusste, dass er was ganz Besonderes ist",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kpvpzW_UgVGOGWo_mXaVT5mANQjn3ImoE",
        "label": "Vom kleinen Waschbären, der sich traute, mutig zu sein",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nCWBT4bA-q87liqUOENx23lPwvPgcbsGQ",
        "label": "Toy Story 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kAKPndRKv5i5ye3OQj6v4FbAP2QCVSIdg",
        "label": "Sofia die Erste - Eine Prinzessin unter Prinzen / Die königliche Übernachtungsparty",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lsprJDxiy7VybynYIzHqFXCve4R9EAPfo",
        "label": "Sofia die Erste - Königliche Zauberschule (Teil 1)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lug6b7z2iyGn_54YVJ6zwr12VQTMcdG9I",
        "label": "Sofia die Erste - Die Zauberschülerin / Ein königliches Chaos",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l8iQUtEpebR5iYCaBFfKpkUqf78mNgZwY",
        "label": "Sofia die Erste - Königliche Zauberschule (Teil 2)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nBltjiSPG-kakIW3xXrvINU13Bc16CbGk",
        "label": "Sofia die Erste - Die Musik der Trolle / Die schüchterne Prinzessin",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mv4gAAP6Odi6_uTTazXSNDl-3liITyWC4",
        "label": "Sofia die Erste - Meerjungfrauen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mQqVhss7QvBmRIhWUw10F3OUADYC0ihks",
        "label": "Sofia die Erste - Abenteuer in der Wüste / Der Haustier-Wettbewerb",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nljg55LpPMXqCJBzVdehVg_uJdQ1zJoPk",
        "label": "Sofia die Erste - Frohes Fest mit König Roland / Der Prinzessinnen-Test",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nrt0UCAnDjETpOUk3m09vXx6oXFB2EJww",
        "label": "Sofia die Erste - Die neue Lehrerin / Prinzessin Schmetterling",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lTvsmqnsMt_A3LVadVOtBCYdYwBft2laM",
        "label": "Sofia die Erste - Der Fluch der Prinzessin Ivy",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kJtpRjSCQYRBHzGcuFWeZXvYVcSdwExU0",
        "label": "Sofia die Erste - Das verhexte Fest / Das Pegasus-Rennen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nPXV9opit7OoyvSLOZky30FrLpcxBf87s",
        "label": "Sofia die Erste - Der Wunschbrunnen / Die Höhle des Jaguars",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n6xgrygYLw9Tcy_Vqp1JZe1YjoMoYcoXk",
        "label": "Sofia die Erste - Ein Geschenk von Herzen / Wo ist Minimus?",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m0hPKy1P9QE2y4thZYMeKW1iadAuFqLqQ",
        "label": "Sofia die Erste - Der Lampengeist / Trolle in Not",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nsBJzhXHfYJRL5b7ePWT8USaWr8pyBsA0",
        "label": "Sofia die Erste - Die geheime Bibliothek / Olaf und die Geschichte von Miss Nettle",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lbf91eQEV3A3nORpohOSLq7Azpkw6TpQE",
        "label": "Sofia die Erste - Die Hexenweihe / Das Drachenfest",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mfop4nUZTa3yXn_jSyktOg_ICrAp6T4fM",
        "label": "Sofia die Erste - Die Kaninchen-Verwechslung / Stürmische Lani",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lxdgvEfuiIPgRmECUgmmb9kTEmux6AQwY",
        "label": "Sofia die Erste - Die Macht des Amuletts / Die Konferenz der Zauberer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lpiIii1iLyhhFL7Wy6C8vHbTTC8whLSJM",
        "label": "Sofia die Erste - Die geheime Bibliothek - Die Geschichte des noblen Ritters / Die geheime Bibliothek - Die Geschichte der Ewigen Flamme",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nVUTWZvOA-dqFFi1d3hV92bVEabd_2ynE",
        "label": "Sofia die Erste - Camp Wildnis-Wald / Königlicher Urlaub",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_llnq4P2pxrf1zc_vdTBvLz-ez_WnVfuww",
        "label": "Sofia die Erste - Die Mystischen Inseln (Teil 1 & 2)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k4XygqSrQHNwhprBGCpc56lm9elFk-mnw",
        "label": "Sofia die Erste - Die Mystischen Inseln (Teil 3 & 4)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mlk7hz4fh71O1wdELogfNrOF4GDTTXHHU",
        "label": "Sofia die Erste - Auf einmal Prinzessin",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_my-pnR6u4KmFr-2cAIyyTnfMk3o9QHBzM",
        "label": "Anna und die wilden Tiere - Die Zähne des Alligators + Wie pupst der Delfin?",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mT2UX0HWg_1S5tn-0MG3dAWyDGGpOey2Q",
        "label": "Anna und die wilden Tiere - Der Falkner und seine Greifvögel + Wie wild ist das Wildpferd",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mKGgQ71T2VGF0rcXlUGcGsvSEPR0JYhjw",
        "label": "Fluch der Karibik - Fremde Gezeiten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mHtO9kOClycCW1UkRokDP_sZ6yuc2_YSM",
        "label": "Fluch der Karibik - Am Ende der Welt",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lAHSAzFZyP9SPNLxVEhJJO01k8TMPNv-E",
        "label": "Fluch der Karibik 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mIHPHb9OHta6RPjd3vZR2gKpkLgQkRNzE",
        "label": "Fluch der Karibik",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mRKqn604hzD9BAuYk2pSlsPZkuk1S1Jac",
        "label": "Fluch der Karibik - Salazars Rache",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nXC4mIAq9Sj5bpJzmXSECKqR7YazNv1pQ",
        "label": "Minions 2 - Auf der Suche nach dem Mini-Boss",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lbROi7OjKXwQxch1kN21HaP3eQHOeMjAM",
        "label": "Minions",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lybh9C2bHKFrnj6fEAq9kU_kJPIgCZKXc",
        "label": "Jim Knopf und Lukas der Lokomotivführer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mL8XIakMMGbRpzYl0N-AP-MIUMNITYX1U",
        "label": "Momo",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kSXJbi_AM-BZOZGnNwgSRlAdIoXryVSN8",
        "label": "Der satanarchäolügenialkohöllische Wunschpunsch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kXXiCH2EvFSH5mkuKU5178pgs6qPtVcDk",
        "label": "Momo",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mq9EeCSkGMZo4Yd57MTMfeRbTbo-Vz5Ig",
        "label": "Wendy 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kkjjRgEkLkOx0fcpHfYdtvXwIMZhsJOAA",
        "label": "Wendy",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kp_48MvIdf0CIOQxb2AdhGM5eDR0lqSW0",
        "label": "Paddington 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mZyuypM6NnuR7S94P0ILBiILhZb1zpfmw",
        "label": "Paddington",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mxe83gXRcV-vpR7KXHM_SbLW6hgzAw5eg",
        "label": "Michel muss mehr Männchen machen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mwEsI9hkHG6ZqR2xj2CrhRFZpuFqwWpbs",
        "label": "Immer dieser Michel",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_llBB5F09mR-y59xOqfXtfxSUZudMv-JGg",
        "label": "Michel bringt die Welt in Ordnung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kpve6O1MFeJC2innaukfOraWOEHyomjHE",
        "label": "Als Michel den Kopf in die Suppenschüssel steckte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mgZx2NeY8E2oDeS0foWwg9-kdhvI5aMEk",
        "label": "Als Michel ein \"Lustiges Leben führte\"",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lCSZHmbFIwd-aqQxqpg_5ka6NxrDQze44",
        "label": "Als Michel sein hundertstes Holzmännchen schnitzte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lV7PzLThlgVveps5dBBB5qerDijjowsf8",
        "label": "Als Michel \"Das große Aufräumen von Katthult\" veranstaltete",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kd0_YxNi0eb3vdTqZi6QmNDSDtwlAFnzE",
        "label": "Als Michel eine Heldentat vollbrachte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mcXFSFjoT4GZOScOR06oBQG5Sm6sqDYpM",
        "label": "Als Michel versuchte, Linas Backenzahn zu ziehen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k-aHXnvyhnC0p4MNew35XinqIbS5Jvu6A",
        "label": "Die unendliche Geschichte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lpeOSlCQ8RBlILpLlDR3Dz-uJLJtuSZpw",
        "label": "Michel muss mehr Männchen machen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lmOJ1gTwh30H-TrvMDMoJ0Be9tRO0qoN8",
        "label": "Michel bringt die Welt in Ordnung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mkvpySvpPKL798u7sVB9QOjUktXNf9ujE",
        "label": "Weihnachten mit Astrid Lindgren",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kbJDfgokRifVHGPKcvNyBaYZqBIz7U03c",
        "label": "Schulbeginn mit Astrid Lindgren",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lhfkB_yItthzO_C1F_dYkObZgVH_O1vyU",
        "label": "Pippi außer Rand und Band",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nDascpKMwl-XKJgHvO7JRsOsyifohwdek",
        "label": "Pippi im Taka-Tuka-Land",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kavr8OpgdL8Qtw2ub1MVC8b0vH80vwwHI",
        "label": "Pippi geht von Bord",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nY3qxurbWZa4pzbm8JA3MMsioemOZSVT0",
        "label": "Pippi Langstrumpf",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lfvKt1ir8O7DL8jyN5QAHtlwLdC1bcl4w",
        "label": "Die Wilden Hühner",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lVVg83AXD4QkbSCAhKDZA5q2EvVHIm9SU",
        "label": "Die Wilden Hühner",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kOc5vs0YA5NABjQPNRHBOcLfqszgQVc7M",
        "label": "Die Pinguine aus Madagascar",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kxipbeZe4CHEDGG1IBNMOE1q3BGCBgFrc",
        "label": "Madagaskar 3 - Flucht durch Europa",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nHgfEWQDvuyKHUT0kvzngSzSUSjllsTKg",
        "label": "Für immer Shrek",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kmiqlQPkr6sSI4PRvR3CjCdbFqPomUAbY",
        "label": "Shrek der Dritte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mQFbkCAfkXkVlkb-f2jCISNXOgaBul4YU",
        "label": "Shrek 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n3Ek0cI8PqEMMGp3cL3U6voDqM9A6MZ30",
        "label": "Shrek",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lf8B7Rto_FygtNXHgTIdYBMSjvxxQyG6U",
        "label": "Vulkane (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nMxG6i6DEkViOWjdGLAYngZopGWJRcT1E",
        "label": "Wale und Delfine (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nGenFwsRj9UiyyW_JeToWUcO0etjOh4Ew",
        "label": "Weltraum (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nH3xWRvDFx8sDNPhnGHy2-iMd7Dublbgc",
        "label": "Dinosaurier (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mL2Ydsjrz__6YtptLzkVTGpN0z5ZJ3LLo",
        "label": "Unsere Erde (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kitKFs_XpbGaVTHs9ZRGYY3trDOOzNmEc",
        "label": "Pferde (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ns497l-VGiCDHY8isQtKoh4o0ZI4sJD8g",
        "label": "Fußball (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ndeAfpo0H_mtFpkFOFbP0eEWgjh_B_Yhc",
        "label": "In der Natur (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kZBkWFFqzaqgwwZGF1AwSUGL_wHIG9v-Q",
        "label": "Das alte Ägypten (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kGp0YUtjUPAWWvwOEIeqsY-71h68udgdk",
        "label": "Detektive und Ermittler (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_na3dYToTEBsVvR33aA_z95Sr3pvtfYkdA",
        "label": "Haustiere (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mbB340T6ZWP1Ye3KeWjC4ytHkuiDvkaSU",
        "label": "Umweltschutz (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lKbxnL7WVRObRcYz5Tp2fa32E0HX-4Esg",
        "label": "Roboter (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lAqv091MpJfrFD0SEzyVcEGfLNBgK08IA",
        "label": "Mein Körper (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nAlhlyxHDGjVpvRs-W4LM8j50-F2xAdgc",
        "label": "Gefährliche Tiere (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kY0Cy58kGjyp9Ov0JEl5v9gqK4YIPpNkU",
        "label": "Im Wald (Wieso? Weshalb? Warum? ERSTLESER)",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m1vGyI1cCVDDIrlQ3E1aE2nf_YHp8fznM",
        "label": "National Geographic Kids: Amazonas-Regenwald",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n4vQH1g4_Qk9Ij7Sn4zD3eAwVDKKjdOS8",
        "label": "National Geographic Kids: Elefanten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lXtRqpjY4FVX1IWO-jJTZF2L5uAnEYd5I",
        "label": "Stockmann",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kr--flk-x2tuXSt0QFHKjz8aWxfHTtQlY",
        "label": "Dr. Brumm und der Megasaurus und weitere Geschichten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m2D0-24hp4udry6-8DgRBlx8EGaXvDzMY",
        "label": "Dr. Brumm feiert Weihnachten / Dr. Brumm versteht das nicht",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mSgdpKUe0h-7BG-u6A3bxDJnnahf5apAU",
        "label": "Die Schnecke und der Buckelwal",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kCinBaMQHLf2sGZzDuJ5IMYwN6RlHyBQI",
        "label": "Die guten alten Zeiten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kmeBWumod9y-EgU57lPSrKRqnEIrodndE",
        "label": "Drachenzähmen leicht gemacht",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kWp1nCuNE9r5z_e03Id1N-3Cu55Z2WxUI",
        "label": "Drachenzähmen leicht gemacht 3",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l_uxeaBeYTHp7YfR_Ysla5Iy3AgFRmczA",
        "label": "Drachenzähmen leicht gemacht 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lp-y5mAS6_UXrwUqn_y1okDAmBKULcOd8",
        "label": "Drachenzähmen leicht gemacht",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nYGcJxw7VmlWg5YIB8mn3wLi_TUMvx1go",
        "label": "Für Hund und Katz ist auch noch Platz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mcglAHuM_7wXMvyLeVkS-mMUFYtp2wZuw",
        "label": "Lieselotte macht nicht mit",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l1jyFg5fuLBZnZR83ExwIVkHEXECt0_60",
        "label": "Ein Platz nur für Lieselotte",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mBrrC_wKDcojNm8UGmx5QC5TWfi6oYY9A",
        "label": "Lieselotte und der verschwundene Apfelkuchen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kPaXIwzMyooY-lYyKWHI420DYd5ltqY8w",
        "label": "Der Lieselotte Geschichtenschatz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lWFk46tu1C5PqYTqem3qmIIGa9DSH-DB4",
        "label": "Das kleine WIR feiert Geburtstag",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ldSjD9xoq9WWIMfZyFLzaQGuCKxoHAwY0",
        "label": "Das kleine WIR / Gemeinsam durch die Trennung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_njo7N9q9TTp_plvqgqlGZJ9dAt5pD2vaU",
        "label": "Das kleine WIR zu Hause",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lO-HNfBu8cHuq2tq_lVcq4ukQpTwODSSg",
        "label": "Das kleine WIR im Kindergarten",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lcSwJzlfKp0lzirfI3KVR6_djT9exCRHc",
        "label": "Das kleine WIR",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kKl4DksXY3PwuKkwPC69Sg9G5ieGYriAU",
        "label": "Marvels Iron Man und seine fantastischen Freunde: 06",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kJVI89BcsaAU9uB_t3RdWNoQoD6K9UwC4",
        "label": "Marvels Iron Man und seine fantastischen Freunde: 05",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_keBsBPd8TDHN59RDOvIERlT3CQsIAjeXA",
        "label": "Marvels Iron Man und seine fantastischen Freunde: 04",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mvaFjVIV7l_zOgZ_64ra0iihxzgW1XSP8",
        "label": "Marvels Iron Man und seine fantastischen Freunde: 03",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kR_Nvl28OMVtZSWml1nUIPNPalHx-X3wY",
        "label": "Marvels Iron Man und seine fantastischen Freunde: 02",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nJbbhBPjIUOnM_yHX6kY3tzsdG5uWePc4",
        "label": "Marvels Iron Man und seine fantastischen Freunde: 01",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kP_Dsbd-F_rpRx0jvMmJZN4kY7WwX8jZA",
        "label": "Marvels Spidey und seine Super-Freunde: 23",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m85jEkTItv0lodkpl6D7Uluq18zugoXE0",
        "label": "Marvels Spidey und seine Super-Freunde: 22",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kGP0rHFspZXCbgDOUNyebn5UYHd7tzonw",
        "label": "Marvels Spidey und seine Super-Freunde: 21",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l-SqSHZGc9D_PNbGP_r4brLaNqF-FAiWY",
        "label": "Marvels Spidey und seine Super-Freunde: 20",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_muLJTaMxs6MEsxrZ6VJvW6jOOrnloU66g",
        "label": "Marvels Spidey und seine Super-Freunde: 19",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mi7X68Tf4KxpRiRminYdsVlZOMXFnD_mE",
        "label": "Marvels Spidey und seine Super-Freunde: 18",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ldyDIX6FAPvbqzEUYfd7sLHA7RzDnYoGQ",
        "label": "Marvels Spidey und seine Super-Freunde: 17",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ni1m5jqeaPnKx5RWjvTrPwAKqURbHTGGI",
        "label": "Marvels Spidey und seine Super-Freunde: 16",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nX2epgcbsva26DJL8cMu5NsXzHruLf2dU",
        "label": "Marvels Spidey und seine Super-Freunde: 15",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mvvU_2ODkoKDuoM6PafITo48wyMrWwszM",
        "label": "Marvels Spidey und seine Super-Freunde: 14",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mm4zg2uv8P3vjUA47E193NFSMslUIEjH0",
        "label": "Marvels Spidey und seine Super-Freunde: 13",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_maiJt1sIyuCSufGA87P44YHIqPLzxfx58",
        "label": "Marvels Spidey und seine Super-Freunde: 12",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nY4HxEvVh41vD6DxCCD-Z2i2FFBkx8aVE",
        "label": "Marvels Spidey und seine Super-Freunde: 11",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ndgBGwUTo-lqxlp4IIq9oUdFyU63Hv1EQ",
        "label": "Marvels Spidey und seine Super-Freunde: 10",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lOF25aD6LsH2daD6ntIeMpQIwozMhdfvY",
        "label": "Marvels Spidey und seine Super-Freunde: 09",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nIZ-f_K-BjrFVZ7vEk3g3LyNahsSe5owI",
        "label": "Marvels Spidey und seine Super-Freunde: 08",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mKBoE4bMdsTsmDGfFYZCGazSDX3wSRDg8",
        "label": "Marvels Spidey und seine Super-Freunde: 07",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lkguizXTDOCO3tby0LlGLicGkTPEe5Hqg",
        "label": "Marvels Spidey und seine Super-Freunde: 06",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lllMb08cdtPTyBwr82LsfHZmmuTim6VkI",
        "label": "Marvels Spidey und seine Super-Freunde: 05",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mt4TC0DEyjXo3dJSStdrofG5ayORcAvds",
        "label": "Marvels Spidey und seine Super-Freunde: 04",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lOEDZb_zTk1vyUEhW4XzZvyGJvMdXd85A",
        "label": "Marvels Spidey und seine Super-Freunde: 03",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mLxxPGkXvLgED7wYJOwEp8DUSzVOOQtU0",
        "label": "Marvels Spidey und seine Super-Freunde: 02",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mNkVu8OS4H6AYbj18LmuGQpKwfTrqWy3o",
        "label": "Marvels Spidey und seine Super-Freunde: 01",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kSX5rN90rg1Usa39MZdURHzLxmvEuS17A",
        "label": "Michel in Der Suppenschüssel",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l-P6wjCCtVMqwx7s8rAgS4nGGjZra-reE",
        "label": "Der Grüffelo",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lhF7sdKpO1AJf3tkSj0ALVsAokKjRHavs",
        "label": "Hexerei in der Schule",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kzVrxJgnruXuKhiBk8bc_cqqVUVEtL6-I",
        "label": "Hexen gibt es doch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mk1rApVK6CxC1T7JfYx53jaJE0BtApAaE",
        "label": "Toy Story 4",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kmLVCReazoOwmF9XVVvgYXJ1RdOPzZFa0",
        "label": "Cars 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l7ClnZldSsZzHDTXeJcysmnEZEG-eX-8s",
        "label": "Coco",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nf9pDKOq0IVh-loWWSF6v2VLm-VJZAokE",
        "label": "Soul",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k8ZIXUjGwX8GXZu4RfHEOSLYlByrxTPPQ",
        "label": "Die Monster AG",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nnhLzV862YYp4wwic75VSXQJWCvxYr0DQ",
        "label": "Die Unglaublichen - The Incredibles",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m3oJuBguPxtknzSnqvQSMGWn6ICf6BPWE",
        "label": "Rot",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lzZjFEUpcdHvCgOVFvkFxuQyprGBHRF-4",
        "label": "Lightyear",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k4GclUyGqUTnFHmSAFXgcXLUhJGu_Dg4A",
        "label": "Cap und Capper",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nmCLOP7hjBJtEVIMEvi0uOwH1RaakvUo8",
        "label": "Ein Königreich für ein Lama",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nvAPM1KYwDmyVcBJkDzeCvushOyCzeY1M",
        "label": "Bärenbrüder",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nZhJ91S_mNEFmyFMvV-N8bY3mhxq2e8-U",
        "label": "Tierisch Wild",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mWaaL1fk_QUpmiBrEtFRf7UFhdvEO6G2g",
        "label": "Strange World",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n0HRLnDJ5o7q1VeH0WrzXAflNYGbFgZPs",
        "label": "Tinker Bell - Ein Sommer voller Abenteuer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nIlfMQgrwbOxbgSPRIixxI3qt1_D4bilM",
        "label": "Die Eiskönigin: Olaf taut auf",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nQbGAQTtMuyp_n7rO7Xz6B-Re4agRiso4",
        "label": "Kung Fu Panda 3",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lqa1SNw9mLihZLbNKqzV7EHhwcC45smGk",
        "label": "Alice im Wunderland - Hinter den Spiegeln",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k8Rx3UELXDLdeVWfA9tFflFBXDMFWxtHs",
        "label": "Tarzan",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ke-thGtflnODrBMuezYbYpy8QSpbdP1Oc",
        "label": "Kung Fu Panda 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mF7TtT8TcZBNPj2wNOsygEGUxPB9fhJRc",
        "label": "Mulan",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_koI0XDzfqYw2soOwJEqtP1FyiAJP_ebuU",
        "label": "Luca",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mlBwAOSeO8VJhCoRM4guDX6imu4giVs8k",
        "label": "Das grosse Krabbeln",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mUJXtJvaGm1o19boWNKPn9zU-am8OXRXQ",
        "label": "Das Dschungelbuch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n2rqUY97UHsO4XcWOTzPbb4bvFl_NhBQg",
        "label": "101 Dalmatiner",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_loAK3fXOH3uOo3T00so5cPnGsYsspZpEQ",
        "label": "Dumbo",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k3wcD9oqepKNt2J1ZBbPuAzSwVDRx_3Gg",
        "label": "A Toy Story: Alles hört auf kein Kommando",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nOc6WKydiRIxbcQOfc-RzJWcj2ueAJpQY",
        "label": "Phineas und Ferb der Film: Candace gegen das Universum",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_muFPBJI4TLYs5fNENHVPal57RJqqrkZ0w",
        "label": "Toy Story 5",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lm8n1UHMVHPKySZ-dRFs_aTYl9x_lAPDI",
        "label": "Der Nussknacker und die vier Reiche",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nJRQQEIIqbhr4kzAJBvDOQLP35g6bNCQM",
        "label": "Onward: Keine halben Sachen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kHFZCUQ8uAA03ClwqmaJyGOmUuEDJmFws",
        "label": "Mickey's Weihnachts-Erzählung",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mM5uoTUzZCg1mBg1zoiNplSA6kRdlGEaw",
        "label": "Der einzig wahre Ivan",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kUz3yb-KbwBsK2pslAd08fwHVPsAdfjNg",
        "label": "Wall-E - Der Letzte räumt die Erde auf",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mKQtP61sPR5npHu7DZtrVFhAQdQo9V-I8",
        "label": "Susi und Strolch 2: Kleine Strolche - Großes Abenteuer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mLkUymz-JBD0gR3Cl9KcbaDmajDq_tETs",
        "label": "Frankenweenie",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k2zoA9rd9BfKTseNVJBvIif9avP46xFws",
        "label": "Die Schöne und das Biest - Weihnachtszauber",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_neRq_XHTqVD1AWQcTs8E7FQL08KB8sOr4",
        "label": "Flora & Ulysses",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ly--6KeCsZMRhG4nTI6uXdIbFEwkaJgo0",
        "label": "Fantasia",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kOGO310iCRP9ATXkZav6dptn8EDHe38ho",
        "label": "Madagascar 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_npX4I2rAwUnbX39bRnWaHy7jrGcKX8LSA",
        "label": "Planes 2 - Immer im Einsatz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_neBCIjeNGVDNWSnBkoE4a0oEydUFyRH8U",
        "label": "The Jungle Book",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lO86h88tvQMYISO9_3k3r7YKYK1pHhwxE",
        "label": "Die Unglaublichen 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kYcYRfvNlZbJJd16ilNswjluxiSvnybuM",
        "label": "Cars",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k0su_4jE-pvnaRx3DR_uzgqvnzVHqHO_k",
        "label": "Dumbo",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mRKkcj-jZYsoxx6zexSQUI0UZSbKFvmpE",
        "label": "Triff die Robinsons",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kQ3XTPCT37ZXx2lumLYJ6DKbFwChnkXYs",
        "label": "Bolt - Ein Hund für alle Fälle",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lkxg2x89y5vfi44HpB_fRY77dHQ8Di7gc",
        "label": "Winnie Puuh - Lustige Jahreszeiten im Hundertmorgenwald",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nxACHw7AuDsAjktLAmdJrbI1Ortwse45w",
        "label": "Mickys total verrücktes Fußballspiel",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mjxN270TdL5rlzL-7Opa2YRiBetDBTwAs",
        "label": "Tim Burton's Nightmare Before Christmas",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nWV9JLxDYVffi_Y3z6dWybb7awjLeRvkw",
        "label": "Maleficent: Mächte der Finsternis",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ks8WMkyqJOBbpzjTbAiouujODFK5GO_zA",
        "label": "Tiggers großes Abenteuer mit Winnie Puuh und seinen Freunden",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kRMBgAEPpzLpCzNhW1ErpslqDegTTTDTA",
        "label": "Himmel und Huhn",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kundgUTfQdcOpKXKaj6VVik5VxrVXv8qw",
        "label": "Die Kühe sind los",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kK8J9XSQLPWmc5hItx9qU9ybeMTvuoPlM",
        "label": "Merida - Legende der Highlands",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mTpfKq3DfbaaGH8hZxbR-5_wtmwggfjF8",
        "label": "Heffalump - Ein neuer Freund für Winnie Puuh",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k1jgDzLL5A_fwHbvbDv3ZoghjzX7_eJW8",
        "label": "Arielle, die Meerjungfrau - Wie alles begann",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kloVPhJNdAVWUVn_1CCAeEouwp4UjICTw",
        "label": "Elliot, der Drache",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_leU1mji7v0fy9yN2_zCsV9AmCJdGd5vWs",
        "label": "Dornröschen",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kV11E1FyEC12rrZSiP1wtUxU3TT5c-MOw",
        "label": "Toy Story 3",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ngoV8tTYHGlQlh8x0YOYlFd-O8YaIlJG0",
        "label": "Baymax - Riesiges Robowabohu",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m_hm-SUaGplqMI8ht6iZeN7Js5r_cB-rk",
        "label": "Alles steht Kopf 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m9K0ZDoAwreKv2zfLLzNsAbEvNcN_TOSI",
        "label": "Tinker Bell und die Piratenfee",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ncTsRBl3ihS8xc2fXuo2lPv04dO1f6KC0",
        "label": "Hoppers",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mIc-VWkQW1EornvdVdv8CIFfq5OOnloAE",
        "label": "Cinderella",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n7GLXBULfc3ScSzTSQeallIozR5ba4a6M",
        "label": "Die Eiskönigin - Völlig Unverfroren",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k1hbEIDe47tFGg80KxSPrzJUB-Yt1lyyc",
        "label": "Cinderella 2 - Träume werden wahr",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n2-ZUhnXeGYmaywf4AcpFudjR10JsbrQo",
        "label": "Elio",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nUcVxlUReyhD771ST9B_53UHaPgNNGRpk",
        "label": "Arielle, die Meerjungfrau",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mNqk3ri39BDq8HqCdr6vftp0EJ04JRp7g",
        "label": "Der Glöckner von Notre Dame",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kKXhJ6GTzojNC72P50parWidxdJ1-EbRI",
        "label": "Arielle, die Meerjungfrau 2 - Sehnsucht nach dem Meer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lqHhBfvgUONgvYU_GOw0L_LIsPd5IXNxU",
        "label": "Cars 3 - Evolution",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lEAY5We7uhhjeCuw89LgsAc9i0qTk8NLc",
        "label": "Cinderella",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nsb0OsuUyDuhKW52EFCLTMv0-vMJ0zBzY",
        "label": "Robin Hood",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kIOCOVKQ1hymSZYSZitxAnc1LBtGQYobI",
        "label": "Winnie Puuh - Der Film",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mBZHU-r4X89vIltngewixsIqZhtpZO-zo",
        "label": "Winnie Puuh auf Großer Reise",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mzo5-o7iRgmG9YJVZFY4n8VhDmYl4oAjQ",
        "label": "Die Monster Uni",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k1NtuVYsO5k0pEW4qvx9DYL7ZiJHJ95S0",
        "label": "Hotel Transsilvanien",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lGV65AB3Czwmze7vTqqSZsykA6kOGAMsU",
        "label": "Ferkels Grosses Abenteuer",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mciDVsg3oLjYKBHtNlF2rSUpzlLjep84o",
        "label": "Pinocchio",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nTgjFjpGwgBQV2WCq7Ekshyy0hngwi_lg",
        "label": "Planes",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nlEen2psNk1p9LJdZYO5gm2YKUR4aXjGA",
        "label": "Bernard & Bianca - Die Mäusepolizei",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ms8Lnv1d7nIyy2coHVKSSddjP5sdTp9Pg",
        "label": "Alice im Wunderland",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kccPvfF199D-xEUPPp_9ge7FqbtuapX4c",
        "label": "Bambi 2 - Der Herr der Wälder",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_ntT0Ve6F3NTuC3KRTgr1O_f44fnPpKBfQ",
        "label": "Die Schöne und das Biest",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mRA_lATsy2YhZrrOCkTYMVQ9mBtJSwQYU",
        "label": "Sing",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kwrZs3W4PNH-aJRUvkOoafbOS_J9zJ7Oo",
        "label": "Aladdin",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nc0WkNNelHnxEg2CWgqoOZxxRxguq6V78",
        "label": "Die Eiskönigin 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kg0qHwby8-YPdDmP6iH5zfEOj8wsfZOb4",
        "label": "Die Schöne und das Biest",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lsM_ClEpmS1qqkXy95F_RTdbkZIyvoQ5I",
        "label": "Arielle, die Meerjungfrau",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mDiC8M2jC1ME7qdPJIg4exPLO4EseVCQc",
        "label": "Raya und der letzte Drache",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kAi57TwgXP3WVsHzZA1jz8A_NWGWPP3vM",
        "label": "Lilo & Stitch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lEqQksSC8weTFhGAnsA35Z63nTbnOuz5A",
        "label": "Lilo & Stitch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nzOzTv6DtDwjF-fnRt5K_xSR1u4d1KWcI",
        "label": "Aladdin",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lvpbmPh_EH97rOu6rYGC-4mGVtaisBILM",
        "label": "Bärenbrüder 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_n-nP-qclR2U3yjcdZ-pvwwoecfo9OGw5A",
        "label": "Ralph reichts",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_l2vxY1WGKjDMX16cSsSDCbHmEvLnClm2M",
        "label": "Schneewittchen und die sieben Zwerge",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lvH5U1ug8PcYe-QvcLqbTdtx3N30W6M8c",
        "label": "Bambi",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mBHMZ1XX4yUic_FiPIypUCbKt-H5bWJxI",
        "label": "Hercules",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nymLr2m79sxm1PiRL15od7M6KP7-v8RjM",
        "label": "Tinker Bell",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lNX0rUnIGzy7-JFvKbs0oSxpAzRCPRed8",
        "label": "Wish",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_muL8Aszjs2LS1rVQKJiwIJJX7DD1wBMHo",
        "label": "Tinker Bell - Die Suche nach dem verlorenen Schatz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nyEgHwTQFtmweDI4mDC-ID0nCH_Tz33PM",
        "label": "Chaos im Netz",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lUDeeTyS6wmAkZhng8HTRfU6UGoCyyeos",
        "label": "Aristocats",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k_xP81n2cp-CAuB8a65pUed-5h4Ixmp44",
        "label": "Rapunzel - Neu Verföhnt",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kUG2V3s93Gvc4JFFHZpdGhEK5FkNvdJs0",
        "label": "Der Schatzplanet",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mDRgeNmjkLEFg78lW_cGP8klR11L6d-0Y",
        "label": "Tarzan 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_laDw1u6K1Y8EKAIzNmwF-43MveI_b8CmY",
        "label": "Tarzan",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mYT2vME3GNSy2akeG5jc9rA74RR-OduYk",
        "label": "Atlantis - Das Geheimnis der verlorenen Stadt",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_k7tY3kG6h6qrg48K4bXmLO0QwGQ84hees",
        "label": "Susi und Strolch",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kw0MiYKPgMzBzH1tAu11nE6Lc4rxh2Wsk",
        "label": "Oben",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mIHDTjeetGqr7X1LLJrNQdhLAiHO6bVbA",
        "label": "Ratatouille",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_mCUNR-Av0GzcrZ9vfuaOIIMlNVBg-95Q8",
        "label": "Encanto",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nuI_CulUwubWa7-lWQql_yH_HG0D7iXPc",
        "label": "Elemental",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lCgHBJzv-CF-T6PoTuphles7HQtVvqFbk",
        "label": "Toy Story",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lQOL4rgUSsbYG3I9Z1MLN9BdaFXQHFPAE",
        "label": "Pocahontas",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kNTbcVMS1WuJM23pQQcX4xADhDgfgdE30",
        "label": "Alles steht Kopf",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kB4Blrc0yyraIEdfY1FlprO6w_yOzrhks",
        "label": "Mulan",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_kbbd0cygGfWMW8OM_IxE4YJ6lD1Hnlfgo",
        "label": "Zoomania 2",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m8WNpYCFjKdk-ddt7gKQNLmY---s83epc",
        "label": "Zoomania",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_m5np3cQD6JI4qqyaKPFkyYJacjmepggw0",
        "label": "Pettersson und Findus",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_lAEv53WjTcYdbezfmqvoRbp0rxbCTTWSk",
        "label": "Kung Fu Panda",
        "language": "de",
        "active": True,
    },

    {
        "type": "album",
        "youtube_id": "OLAK5uy_nT1mL8aZvxqfIRFN9L8FgIzfvk6HUkd0I",
        "label": "Madagascar",
        "language": "de",
        "active": True,
    },

    # {
    #     "type": "channel",
    #     "youtube_id": "UC_REPLACE_WITH_REAL_CHANNEL_ID",
    #     "label": "Hörspiele für Kinder (placeholder)",
    #     "language": "de",
    #     "active": False,
    # },
    # {
    #     "type": "channel",
    #     "youtube_id": "UC_REPLACE_WITH_REAL_CHANNEL_ID",
    #     "label": "Disney Hörspiele (placeholder)",
    #     "language": "de",
    #     "active": False,
    # },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_mSqQ0DFEOq4ehi5QCmGcMbse1XPGrH9Jg",
        "label": "Findet Nemo",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_kWp4zrOmfr7_cHq_gimr2USOc7LHme7PQ",
        "label": "Findet Dorie",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_kCqtsmYi_20kuxHQf8WBmy9L7jhSnhe78",
        "label": "Der König der Löwen",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_m_ZAOgZp19B5aS8BSI533zAmijpecO9jc",
        "label": "Mufasa: Der König der Löwen",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_k5Z43Vmx4X97Cn_94eb-kYv61EYRvx4e4",
        "label": "Der König der Löwen",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_kUcmQbAHGkB0ML_QLqW85icbTMlbzQ7X8",
        "label": "Der König der Löwen 2 - Simbas Königreich",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_mUHEROIxVoKVrIDtQ_C1odIq7W7JqxiDs",
        "label": "Der König der Löwen 3 - Hakuna Matata",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_nMtWXXdz9mDJJzBfIB66BT5ppudiV5eSk",
        "label": "Vaiana",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_mlxW-N-Rs4Ezsg-cML8PncH7s_n4IV1QA",
        "label": "Vaiana 2",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_m_h-aUU1R1qE6LcDBTEZ3kd1jr-spRZns",
        "label": "Peter Pan",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_nZLW8_8zkzseZZnwEYWYC_x2q9ILwkJH4",
        "label": "Peter Pan 2 - Neue Abenteuer in Nimmer Land",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_mIwvauQpR3lTqtVwm-6a2IsONlCtc08Ps",
        "label": "Peter Pan & Wendy",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_kDNe9h1vmPckr-4AMKagUD6TiYj2LOfb4",
        "label": "Küss den Frosch",
        "language": "de",
        "active": True,
    },
    {
        "type": "album",
        "youtube_id": "OLAK5uy_nXayOLN8th_TQrewhWmRfRkZ90weYcWiw",
        "label": "Arlo & Spot",
        "language": "de",
        "active": True,
    },
    # {
    #     "type": "album",
    #     "youtube_id": "URL_URL_URL_URL_URL_URL_",
    #     "label": "TITLE_TITLE_TITLE_TITLE_",
    #     "language": "de",
    #     "active": True,
    # },
    # {
    #     "type": "album",
    #     "youtube_id": "URL_URL_URL_URL_URL_URL_",
    #     "label": "TITLE_TITLE_TITLE_TITLE_",
    #     "language": "de",
    #     "active": True,
    # },
    # {
    #     "type": "album",
    #     "youtube_id": "URL_URL_URL_URL_URL_URL_",
    #     "label": "TITLE_TITLE_TITLE_TITLE_",
    #     "language": "de",
    #     "active": True,
    # },
    # {
    #     "type": "album",
    #     "youtube_id": "URL_URL_URL_URL_URL_URL_",
    #     "label": "TITLE_TITLE_TITLE_TITLE_",
    #     "language": "de",
    #     "active": True,
    # },
    # {
    #     "type": "album",
    #     "youtube_id": "URL_URL_URL_URL_URL_URL_",
    #     "label": "TITLE_TITLE_TITLE_TITLE_",
    #     "language": "de",
    #     "active": True,
    # },
    # {
    #     "type": "album",
    #     "youtube_id": "URL_URL_URL_URL_URL_URL_",
    #     "label": "TITLE_TITLE_TITLE_TITLE_",
    #     "language": "de",
    #     "active": True,
    # },
]
