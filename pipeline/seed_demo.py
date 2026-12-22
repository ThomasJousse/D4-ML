"""
Generate a realistic Decathlon Cycle demo catalog (data/demo_cycle_catalog.json)
covering all 5 categories, exhaustive workshop specs, 7-digit article codes,
bidirectional bike <-> spare-part compatibilities, archived classics, and price/new diffs.
"""

from __future__ import annotations

import json
from pathlib import Path


def build_demo_products() -> list[dict]:
    return [
        # =====================================================================
        # 1. VÉLOS (VTT, Route, Gravel, Ville, VAE, Cargo, Pliant, VTC, Enfant)
        # =====================================================================
        {
            "model_code": "8607120",
            "name": "VTT Randonnée EXPL 540 29\" Bleu / Noir",
            "brand": "ROCKRIDER",
            "category": "Vélos",
            "subcategory": "VTT Randonnée",
            "price": 749.99,
            "old_price": 799.99,
            "previous_price": 799.99,
            "price_delta": -50.0,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 482,
            "summary": "VTT semi-rigide 29\" Tubeless Ready, fourche air X-Fusion 120 mm, monoplateau Shimano Deore 1x10v et freins disques hydrauliques Tektro.",
            "description": "Conçu pour les randonnées VTT sportives de 2 à 4 h toute l'année. Cadre aluminium 6061 géométrie confort/contrôle avec axes traversants Boost, fourche pneumatique X-Fusion RC32 120 mm blocable au cintre et roues 29\" Tubeless Ready.",
            "key_specs": {
                "discipline": "VTT Randonnée",
                "taille_roue": "29\"",
                "transmission": "1x10v",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "13.3 kg",
                "assistance": "Musculaire"
            },
            "tags": ["29\"", "Monoplateau 10v", "Fourche Air 120mm", "Boost", "Tubeless Ready", "Hydraulique"],
            "product_url": "https://www.decathlon.fr/search?Ntt=8607120",
            "support_url": "https://support.decathlon.fr/search?q=8607120",
            "specs": [
                {
                    "group": "Cadre & Suspension",
                    "items": [
                        {"label": "Cadre", "value": "Aluminium 6061, tubes hydroformés, 1,8 kg en M"},
                        {"label": "Axes", "value": "Boost traversant AV 15x110 mm / AR 12x148 mm"},
                        {"label": "Boîtier de pédalier", "value": "Fileté BSA 73 mm"},
                        {"label": "Fourche", "value": "X-Fusion RC32 Air 120 mm, blocage au guidon, plongeurs 32 mm"},
                        {"label": "Patte de dérailleur", "value": "Réf. atelier 8640215 (axe traversant EXPL)"}
                    ]
                },
                {
                    "group": "Transmission",
                    "items": [
                        {"label": "Configuration", "value": "Monoplateau 1x10 vitesses"},
                        {"label": "Pédalier", "value": "Prowheel Charm 30 dents, manivelles 170 mm (S/M) / 175 mm (L/XL)"},
                        {"label": "Dérailleur arrière", "value": "Shimano Deore RD-M4120 Shadow+"},
                        {"label": "Cassette", "value": "Microshift / Shimano 11-46 dents (10v)"},
                        {"label": "Chaîne", "value": "KMC X10 (10 vitesses, attache rapide)"}
                    ]
                },
                {
                    "group": "Freinage",
                    "items": [
                        {"label": "Freins", "value": "Tektro TK-M276 hydrauliques (huile minérale)"},
                        {"label": "Disques", "value": "180 mm avant / 160 mm arrière (fixation 6 trous)"},
                        {"label": "Plaquettes compatibles", "value": "Type Shimano B05S / Tektro E10.11 (Réf. 8325111)"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Jantes", "value": "Rockrider Tubeless Ready 23 mm interne, 32 rayons"},
                        {"label": "Pneus d'origine", "value": "Kenda Booster 29 x 2.20 (ETRTO 56-622)"},
                        {"label": "Valve", "value": "Presta 48 mm"}
                    ]
                },
                {
                    "group": "Poste de pilotage & Tailles",
                    "items": [
                        {"label": "Cintre", "value": "Aluminium 720 mm, rise 15 mm, Ø 31,8 mm"},
                        {"label": "Tige de selle", "value": "Ø 31,6 mm (compatible tige télescopique routage interne)"},
                        {"label": "Poids (taille M)", "value": "13,3 kg sans pédales"},
                        {"label": "Garantie", "value": "À vie cadre, potence, cintre / 2 ans pièces hors usure"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4291101", "size": "S (150-164 cm)", "color": "Bleu / Noir", "ean": "3608439521011", "price": 749.99, "weight": "13.1 kg"},
                {"article_code": "4291102", "size": "M (165-174 cm)", "color": "Bleu / Noir", "ean": "3608439521028", "price": 749.99, "weight": "13.3 kg"},
                {"article_code": "4291103", "size": "L (175-184 cm)", "color": "Bleu / Noir", "ean": "3608439521035", "price": 749.99, "weight": "13.6 kg"},
                {"article_code": "4291104", "size": "XL (185-200 cm)", "color": "Bleu / Noir", "ean": "3608439521042", "price": 749.99, "weight": "13.9 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8325111", "relation": "Plaquettes frein"},
                {"target_model_code": "8640215", "relation": "Patte de dérailleur"},
                {"target_model_code": "8311102", "relation": "Chambre à air 29\""},
                {"target_model_code": "8647582", "relation": "Pneu 29\" compatible"},
                {"target_model_code": "8542610", "relation": "Chaîne 10v"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"}
            ]
        },
        {
            "model_code": "8731671",
            "name": "VTT Cross-Country RACE 740 Carbone 29\"",
            "brand": "ROCKRIDER",
            "category": "Vélos",
            "subcategory": "VTT Cross-Country",
            "price": 1799.99,
            "is_new": True,
            "status": "active",
            "rating": 4.8,
            "review_count": 134,
            "summary": "Cadre 100% carbone 1150 g, fourche RockShox Recon Gold RL 100 mm, SRAM GX Eagle 12v et freins SRAM Level T.",
            "description": "Pensé pour la performance en Cross-Country et marathons VTT. Cadre fibre haut module avec géométrie moderne (angle de direction 68°), roues Sun Ringle Duroc 30 Tubeless Ready et transmission 1x12v SRAM GX Eagle 10-52.",
            "key_specs": {
                "discipline": "VTT Cross-Country",
                "taille_roue": "29\"",
                "transmission": "1x12v",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Carbone",
                "poids": "11.4 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Carbone", "XC", "12v GX Eagle", "29\"", "Boost", "Tubeless Ready"],
            "product_url": "https://www.decathlon.fr/search?Ntt=8731671",
            "support_url": "https://support.decathlon.fr/search?q=8731671",
            "specs": [
                {
                    "group": "Cadre & Suspension",
                    "items": [
                        {"label": "Cadre", "value": "Carbone HM 1150 g (taille M), PressFit 92, Boost 12x148 mm"},
                        {"label": "Fourche", "value": "RockShox Recon Gold RL 100 mm, blocage Combolock 2 positions"},
                        {"label": "Patte de dérailleur", "value": "Standard SRAM UDH (Universal Derailleur Hanger)"}
                    ]
                },
                {
                    "group": "Transmission",
                    "items": [
                        {"label": "Groupe", "value": "SRAM GX Eagle 12 vitesses"},
                        {"label": "Cassette", "value": "SRAM PG-1230 11-50 ou XG-1275 10-52 (corps XD)"},
                        {"label": "Pédalier", "value": "Truvativ Stylo 6K 32 dents Direct Mount"},
                        {"label": "Chaîne", "value": "SRAM GX Eagle 12v (PowerLock)"}
                    ]
                },
                {
                    "group": "Freinage",
                    "items": [
                        {"label": "Freins", "value": "SRAM Level T hydrauliques (liquide DOT 5.1)"},
                        {"label": "Disques", "value": "180 mm AV / 160 mm AR 6 trous"},
                        {"label": "Plaquettes compatibles", "value": "SRAM Level / Avid Elixir organiques (Réf. 8521940)"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Roues", "value": "Sun Ringle Duroc 30 Comp 29\" Tubeless Ready"},
                        {"label": "Pneus", "value": "Vittoria Barzo 29x2.25 AV / Mezcal 29x2.25 AR"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4512201", "size": "S (150-164 cm)", "color": "Noir Carbone / Bleu", "ean": "3608439881014", "price": 1799.99, "weight": "11.2 kg"},
                {"article_code": "4512202", "size": "M (165-174 cm)", "color": "Noir Carbone / Bleu", "ean": "3608439881021", "price": 1799.99, "weight": "11.4 kg"},
                {"article_code": "4512203", "size": "L (175-184 cm)", "color": "Noir Carbone / Bleu", "ean": "3608439881038", "price": 1799.99, "weight": "11.6 kg"},
                {"article_code": "4512204", "size": "XL (185-200 cm)", "color": "Noir Carbone / Bleu", "ean": "3608439881045", "price": 1799.99, "weight": "11.9 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8521940", "relation": "Plaquettes SRAM Level"},
                {"target_model_code": "8652112", "relation": "Chaîne 12v"},
                {"target_model_code": "8311102", "relation": "Chambre à air 29\""},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"}
            ]
        },
        {
            "model_code": "8667851",
            "name": "VTT Électrique Tout Suspendu E-EXPL 520 S 29\" 500 Wh",
            "brand": "ROCKRIDER",
            "category": "Vélos",
            "subcategory": "VTT Électrique (VAE)",
            "price": 2499.99,
            "previous_price": 2699.99,
            "price_delta": -200.0,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 215,
            "summary": "VTTAE tout-suspendu 140 mm, moteur central Brose Drive T 70 Nm, batterie intégrée 500 Wh (extensible +360 Wh), Microshift Advent X 10v.",
            "description": "Idéal pour les sorties tout-terrain avec fort dénivelé. Motorisation centrale Brose T aluminium 70 Nm silencieuse à courroie interne, débattement 140 mm AV/AR et freins Tektro 4 pistons 203 mm.",
            "key_specs": {
                "discipline": "VTT Électrique",
                "taille_roue": "29\"",
                "transmission": "1x10v",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "24.4 kg",
                "assistance": "Électrique (VAE)",
                "couple_moteur": "70 Nm",
                "batterie": "500 Wh"
            },
            "tags": ["VAE", "Tout-suspendu 140mm", "Brose 70Nm", "500Wh", "Advent X 10v", "4 pistons"],
            "product_url": "https://www.decathlon.fr/search?Ntt=8667851",
            "support_url": "https://support.decathlon.fr/search?q=8667851",
            "specs": [
                {
                    "group": "Assistance Électrique",
                    "items": [
                        {"label": "Moteur", "value": "Brose Drive T Aluminium central, 70 Nm, 250 W nominal (max 320%)"},
                        {"label": "Batterie", "value": "Intégrée amovible 500 Wh (36V, 13,8 Ah) — compatible Range Extender 360 Wh"},
                        {"label": "Écran / Commande", "value": "Ergo 900 couleur TFT, Bluetooth appli Decathlon Ride"},
                        {"label": "Chargeur", "value": "4A — charge complète env. 4h30"}
                    ]
                },
                {
                    "group": "Cadre & Suspensions",
                    "items": [
                        {"label": "Débattement", "value": "140 mm avant / 140 mm arrière"},
                        {"label": "Fourche", "value": "X-Fusion McQueen R 140 mm, plongeurs 34 mm"},
                        {"label": "Amortisseur", "value": "X-Fusion O2 Pro R 210x55 mm"},
                        {"label": "Patte de dérailleur", "value": "Réf. 8640215 (axe traversant Boost)"}
                    ]
                },
                {
                    "group": "Transmission & Freinage",
                    "items": [
                        {"label": "Dérailleur arrière", "value": "Microshift Advent X 10v avec embrayage (Réf. 8640990)"},
                        {"label": "Cassette", "value": "Microshift Advent X 11-48 dents 10v (Réf. 8640992)"},
                        {"label": "Freins", "value": "Tektro M530 hydrauliques 4 pistons, disques 203 mm AV / 203 mm AR"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Pneus", "value": "Rockrider Grip 500 29 x 2.40 Tubeless Ready (Réf. 8647582)"},
                        {"label": "Poids (taille M)", "value": "24,4 kg (batterie incluse)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4428101", "size": "S (150-164 cm)", "color": "Jaune Mangue / Noir", "ean": "3608439678511", "price": 2499.99, "weight": "24.2 kg"},
                {"article_code": "4428102", "size": "M (165-174 cm)", "color": "Jaune Mangue / Noir", "ean": "3608439678528", "price": 2499.99, "weight": "24.4 kg"},
                {"article_code": "4428103", "size": "L (175-184 cm)", "color": "Jaune Mangue / Noir", "ean": "3608439678535", "price": 2499.99, "weight": "24.7 kg"},
                {"article_code": "4428104", "size": "XL (185-200 cm)", "color": "Jaune Mangue / Noir", "ean": "3608439678542", "price": 2499.99, "weight": "25.0 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8640990", "relation": "Dérailleur Advent X 10v"},
                {"target_model_code": "8640992", "relation": "Cassette 11-48 10v"},
                {"target_model_code": "8647582", "relation": "Pneu Grip 500 29x2.4"},
                {"target_model_code": "8640215", "relation": "Patte de dérailleur"},
                {"target_model_code": "8542610", "relation": "Chaîne 10v"},
                {"target_model_code": "8311102", "relation": "Chambre à air 29\""}
            ]
        },
        {
            "model_code": "8582845",
            "name": "VTT Tout Suspendu ST 530 S 27,5\" Noir / Rouge",
            "brand": "ROCKRIDER",
            "category": "Vélos",
            "subcategory": "VTT Randonnée",
            "price": 549.99,
            "is_new": False,
            "status": "active",
            "rating": 4.5,
            "review_count": 890,
            "summary": "VTT tout-suspendu 120 mm accessible en 27,5\", monoplateau Microshift 1x9v et freins à disques hydrauliques.",
            "description": "Confort maximal sur chemins cassants grâce à sa double suspension 120 mm et sa géométrie relevée. Monoplateau 32T simple d'utilisation et freins hydrauliques 160 mm.",
            "key_specs": {
                "discipline": "VTT Randonnée",
                "taille_roue": "27.5\"",
                "transmission": "1x9v",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "15.8 kg",
                "assistance": "Musculaire"
            },
            "tags": ["27.5\"", "Tout-suspendu", "1x9v", "Hydraulique"],
            "specs": [
                {
                    "group": "Cadre & Suspensions",
                    "items": [
                        {"label": "Cadre", "value": "Aluminium 6061, suspension monopivot 120 mm, axe QR 9x135 mm"},
                        {"label": "Fourche", "value": "Rockrider U-FIT 120 mm réglable en précontrainte selon poids"},
                        {"label": "Amortisseur", "value": "Hydraulique ressort 190x51 mm"}
                    ]
                },
                {
                    "group": "Transmission & Freinage",
                    "items": [
                        {"label": "Transmission", "value": "Microshift Advent 1x9 vitesses (plateau 32T, cassette 11-42)"},
                        {"label": "Freins", "value": "Tektro / Btwin hydrauliques 160 mm AV/AR (plaquettes B05S)"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Pneus", "value": "Rockrider All Conditions 27,5 x 2.0 (ETRTO 50-584)"},
                        {"label": "Valve", "value": "Schrader (grosse valve)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4118501", "size": "S (150-164 cm)", "color": "Noir / Rouge", "ean": "3608439582811", "price": 549.99, "weight": "15.6 kg"},
                {"article_code": "4118502", "size": "M (165-174 cm)", "color": "Noir / Rouge", "ean": "3608439582828", "price": 549.99, "weight": "15.8 kg"},
                {"article_code": "4118503", "size": "L (175-184 cm)", "color": "Noir / Rouge", "ean": "3608439582835", "price": 549.99, "weight": "16.1 kg"},
                {"article_code": "4118504", "size": "XL (185-200 cm)", "color": "Noir / Rouge", "ean": "3608439582842", "price": 549.99, "weight": "16.3 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8325111", "relation": "Plaquettes frein"},
                {"target_model_code": "8311104", "relation": "Chambre à air 27.5\" Schrader"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"}
            ]
        },
        {
            "model_code": "8668512",
            "name": "Vélo de Route Carbone NCR CF Shimano Tiagra 10v",
            "brand": "VAN RYSEL",
            "category": "Vélos",
            "subcategory": "Vélo de Route",
            "price": 1599.99,
            "is_new": True,
            "status": "active",
            "rating": 4.8,
            "review_count": 176,
            "summary": "Route carbone polyvalent (dégagement pneus jusqu'à 35 mm), freins hydrauliques Shimano Tiagra 2x10v, roues Fulcrum Racing 700.",
            "description": "Neo Racer Carbone : le premier vélo carbone Van Rysel ultra-polyvalent route/all-road. Cadre 1200 g + fourche carbone 413 g, freinage hydraulique Tiagra et dégagement 35 mm pour passer sur chemins blancs.",
            "key_specs": {
                "discipline": "Route",
                "taille_roue": "700c",
                "transmission": "2x10v",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Carbone",
                "poids": "9.0 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Carbone", "Tiagra 10v", "Disques Hydro", "700c", "Dégagement 35mm"],
            "specs": [
                {
                    "group": "Cadre & Fourche",
                    "items": [
                        {"label": "Cadre / Fourche", "value": "100% Carbone, axes traversants 12x100 / 12x142 mm, dégagement max 35 mm"},
                        {"label": "Boîtier", "value": "PressFit 86"},
                        {"label": "Patte de dérailleur", "value": "Réf. atelier 8661209 (Van Rysel / Triban axe traversant)"}
                    ]
                },
                {
                    "group": "Transmission",
                    "items": [
                        {"label": "Groupe", "value": "Shimano Tiagra R4720 2x10 vitesses"},
                        {"label": "Pédalier", "value": "Compact 50/34 dents"},
                        {"label": "Cassette", "value": "11-32 dents (10v)"},
                        {"label": "Chaîne", "value": "KMC X10 (Réf. 8542610)"}
                    ]
                },
                {
                    "group": "Freinage",
                    "items": [
                        {"label": "Étriers", "value": "Shimano Tiagra BR-R4770 Flat Mount hydrauliques (huile minérale)"},
                        {"label": "Disques", "value": "160 mm AV / 140 mm AR Centerlock"},
                        {"label": "Plaquettes compatibles", "value": "Shimano L05A / K05S résine à ailettes (Réf. 8658120)"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Roues", "value": "Fulcrum Racing 700 DB Tubeless Ready"},
                        {"label": "Pneus", "value": "Hutchinson Perf 700x28c (ETRTO 28-622)"},
                        {"label": "Poids (taille M)", "value": "9,0 kg sans pédales"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4580101", "size": "XS (155-165 cm)", "color": "Gris Lilas", "ean": "3608439685101", "price": 1599.99, "weight": "8.8 kg"},
                {"article_code": "4580102", "size": "S (165-173 cm)", "color": "Gris Lilas", "ean": "3608439685102", "price": 1599.99, "weight": "8.9 kg"},
                {"article_code": "4580103", "size": "M (173-181 cm)", "color": "Gris Lilas", "ean": "3608439685103", "price": 1599.99, "weight": "9.0 kg"},
                {"article_code": "4580104", "size": "L (181-189 cm)", "color": "Gris Lilas", "ean": "3608439685104", "price": 1599.99, "weight": "9.2 kg"},
                {"article_code": "4580105", "size": "XL (189-200 cm)", "color": "Gris Lilas", "ean": "3608439685105", "price": 1599.99, "weight": "9.4 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8658120", "relation": "Plaquettes Shimano L05A"},
                {"target_model_code": "8661209", "relation": "Patte de dérailleur"},
                {"target_model_code": "8311108", "relation": "Chambre à air 700x25-32"},
                {"target_model_code": "8542610", "relation": "Chaîne 10v"},
                {"target_model_code": "8386998", "relation": "Pneu route 700x28"}
            ]
        },
        {
            "model_code": "8529300",
            "name": "Vélo de Route EDR AF Shimano 105 11v Noir",
            "brand": "VAN RYSEL",
            "category": "Vélos",
            "subcategory": "Vélo de Route",
            "price": 1199.99,
            "previous_price": 1149.99,
            "price_delta": 50.0,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 512,
            "summary": "Aluminium léger 8,8 kg, groupe complet Shimano 105 R7000 2x11v, freinage patins direct mount et roues Fulcrum Racing 6.",
            "description": "L'Endurance Racer Aluminium : un rapport poids/rendement redoutable avec cadre alu épaisseur variable, fourche carbone/alu et transmission intégrale Shimano 105 11 vitesses.",
            "key_specs": {
                "discipline": "Route",
                "taille_roue": "700c",
                "transmission": "2x11v",
                "freinage": "Patins",
                "materiau_cadre": "Aluminium",
                "poids": "8.8 kg",
                "assistance": "Musculaire"
            },
            "tags": ["105 11v", "8.8 kg", "Patins", "Fulcrum", "700c"],
            "specs": [
                {
                    "group": "Cadre & Fourche",
                    "items": [
                        {"label": "Cadre", "value": "Aluminium 6061 T6 épaisseur variable (1450 g en M)"},
                        {"label": "Fourche", "value": "Carbone pivot aluminium, freinage patins"}
                    ]
                },
                {
                    "group": "Transmission & Freinage",
                    "items": [
                        {"label": "Groupe complet", "value": "Shimano 105 R7000 2x11v (50/34, cassette 11-32)"},
                        {"label": "Dérailleur AR", "value": "Shimano 105 RD-R7000 GS chape moyenne (Réf. 8543115)"},
                        {"label": "Freins", "value": "Patins Shimano 105 BR-R7000"},
                        {"label": "Chaîne", "value": "KMC X11 / Shimano HG601 11v (Réf. 8542611)"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Roues", "value": "Fulcrum Racing 6 (poids paire 1760 g)"},
                        {"label": "Pneus", "value": "Michelin Lithion 2 700x25c (compatible jusqu'à 28c)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4012901", "size": "XS (155-165 cm)", "color": "Noir Brillant", "ean": "3608439529301", "price": 1199.99, "weight": "8.6 kg"},
                {"article_code": "4012902", "size": "S (165-173 cm)", "color": "Noir Brillant", "ean": "3608439529302", "price": 1199.99, "weight": "8.7 kg"},
                {"article_code": "4012903", "size": "M (173-181 cm)", "color": "Noir Brillant", "ean": "3608439529303", "price": 1199.99, "weight": "8.8 kg"},
                {"article_code": "4012904", "size": "L (181-189 cm)", "color": "Noir Brillant", "ean": "3608439529304", "price": 1199.99, "weight": "9.0 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8542611", "relation": "Chaîne 11v"},
                {"target_model_code": "8543115", "relation": "Dérailleur 105 R7000"},
                {"target_model_code": "8543118", "relation": "Cassette 11v 11-32"},
                {"target_model_code": "8311108", "relation": "Chambre à air 700x25-32"},
                {"target_model_code": "8386998", "relation": "Pneu 700x28"}
            ]
        },
        {
            "model_code": "8587697",
            "name": "Vélo Gravel GRVL 520 Subcompact Shimano 105 11v",
            "brand": "TRIBAN",
            "category": "Vélos",
            "subcategory": "Gravel",
            "price": 1199.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 328,
            "summary": "Gravel polyvalent bikepacking, pédalier subcompact 48/32 Shimano 105 11v, freins hybrides TRP HY/RD et pneus Hutchinson Touareg 40 mm.",
            "description": "Géométrie confort avec inserts garde-boue et porte-bagages, cintre évasé flare 16°, freins à disques mécaniques/hydrauliques TRP HY/RD faciles à entretenir en voyage.",
            "key_specs": {
                "discipline": "Gravel",
                "taille_roue": "700c",
                "transmission": "2x11v",
                "freinage": "Disque hybride",
                "materiau_cadre": "Aluminium 6061",
                "poids": "10.7 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Gravel", "Subcompact 48/32", "105 11v", "TRP HY/RD", "Bikepacking"],
            "specs": [
                {
                    "group": "Cadre & Fourche",
                    "items": [
                        {"label": "Cadre", "value": "Aluminium 6061 T6, œillets porte-bagages & garde-boue, dégagement 42 mm"},
                        {"label": "Fourche", "value": "Fourreaux carbone / pivot alu, inserts 3 points (max 9 kg)"}
                    ]
                },
                {
                    "group": "Transmission & Freinage",
                    "items": [
                        {"label": "Transmission", "value": "Shimano 105 R7000 2x11v, pédalier Praxis Alba 48/32, cassette 11-32"},
                        {"label": "Freins", "value": "TRP HY/RD (tirage câble, étrier hydraulique huile minérale), disques 160 mm 6 trous"},
                        {"label": "Plaquettes compatibles", "value": "Shimano B05S / M525 (Réf. 8325111)"}
                    ]
                },
                {
                    "group": "Roues & Pneus",
                    "items": [
                        {"label": "Roues", "value": "Triban Gravel 700x23c Tubeless Ready"},
                        {"label": "Pneus", "value": "Hutchinson Touareg 700x40 Tan Wall Tubeless Ready (ETRTO 40-622)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4208701", "size": "XS (155-165 cm)", "color": "Bordeaux", "ean": "3608439587601", "price": 1199.99, "weight": "10.5 kg"},
                {"article_code": "4208702", "size": "S (165-173 cm)", "color": "Bordeaux", "ean": "3608439587602", "price": 1199.99, "weight": "10.6 kg"},
                {"article_code": "4208703", "size": "M (173-181 cm)", "color": "Bordeaux", "ean": "3608439587603", "price": 1199.99, "weight": "10.7 kg"},
                {"article_code": "4208704", "size": "L (181-189 cm)", "color": "Bordeaux", "ean": "3608439587604", "price": 1199.99, "weight": "10.9 kg"},
                {"article_code": "4208705", "size": "XL (189-200 cm)", "color": "Bordeaux", "ean": "3608439587605", "price": 1199.99, "weight": "11.1 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8325111", "relation": "Plaquettes TRP HY/RD (B05S)"},
                {"target_model_code": "8542611", "relation": "Chaîne 11v"},
                {"target_model_code": "8543118", "relation": "Cassette 11v 11-32"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"}
            ]
        },
        {
            "model_code": "8605298",
            "name": "Vélo de Ville Électrique Automatique LD 920 E Cadre Haut",
            "brand": "BTWIN",
            "category": "Vélos",
            "subcategory": "VAE Ville / Vélotaf",
            "price": 2499.99,
            "previous_price": 2999.99,
            "price_delta": -500.0,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 289,
            "summary": "VAE vélotaf révolutionnaire à moteur Owuru 65 Nm boîte automatique continue (CVT), batterie 702 Wh (jusqu'à 150 km) et GPS intégré.",
            "description": "Plus jamais besoin de passer les vitesses : le moteur central Owuru à variation continue ajuste la cadence en temps réel. Équipement urbain complet (éclairage 30 lux intégré, garde-boue, porte-bagages 27 kg, traceur GPS 4G).",
            "key_specs": {
                "discipline": "VAE Ville / Vélotaf",
                "taille_roue": "28\" / 700c",
                "transmission": "Automatique CVT",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "26.1 kg",
                "assistance": "Électrique (VAE)",
                "couple_moteur": "65 Nm",
                "batterie": "702 Wh"
            },
            "tags": ["VAE", "Boîte Auto Owuru", "702 Wh", "GPS intégré", "Vélotaf", "65 Nm"],
            "specs": [
                {
                    "group": "Motorisation & Connectivité",
                    "items": [
                        {"label": "Moteur", "value": "Owuru E2Drive central automatique continu (CVT), 65 Nm"},
                        {"label": "Batterie", "value": "Intégrée amovible 702 Wh (48V, 14,6 Ah) — autonomie 80 à 150 km"},
                        {"label": "Connectivité", "value": "Module GPS / 4G intégré (géolocalisation & alerte mouvement via Decathlon Mobility)"},
                        {"label": "Chaîne / Transmission", "value": "Chaîne mono-vitesse renforcée KMC Z1 eHX Narrow (sans dérailleur)"}
                    ]
                },
                {
                    "group": "Partie Cycle & Équipement",
                    "items": [
                        {"label": "Fourche", "value": "Headshock intégrée 30 mm"},
                        {"label": "Freins", "value": "Tektro R280 hydrauliques, disques 180 mm AV / 160 mm AR"},
                        {"label": "Pneus", "value": "Vittoria E-Randonneur Tech 700x38c anti-crevaison (ETRTO 40-622)"},
                        {"label": "Porte-bagages", "value": "Intégré 27 kg, compatible siège bébé & sacoches OneSecondClip"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4390201", "size": "M (165-175 cm)", "color": "Vert Sauge", "ean": "3608439605201", "price": 2499.99, "weight": "26.0 kg"},
                {"article_code": "4390202", "size": "L (175-185 cm)", "color": "Vert Sauge", "ean": "3608439605202", "price": 2499.99, "weight": "26.1 kg"},
                {"article_code": "4390203", "size": "XL (185-195 cm)", "color": "Vert Sauge", "ean": "3608439605203", "price": 2499.99, "weight": "26.3 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8325111", "relation": "Plaquettes frein"},
                {"target_model_code": "8386920", "relation": "Pneu Marathon Plus 700x38"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"},
                {"target_model_code": "8331481", "relation": "Antivol U 920 ART2"}
            ]
        },
        {
            "model_code": "8605830",
            "name": "Vélo Cargo Électrique Longtail R500E V2 Vert Sauge",
            "brand": "BTWIN",
            "category": "Vélos",
            "subcategory": "Cargo / Longtail VAE",
            "price": 2799.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 640,
            "summary": "Cargo électrique Longtail charge utile 170 kg (80 kg à l'arrière = 2 enfants), moteur roue AR 58 Nm, batterie 672 Wh, gâchette démarrage 6 km/h.",
            "description": "Remplace la voiture au quotidien : cadre allongé avec barres de maintien, repose-pieds et panier avant inclus, roue avant 26\" et roue arrière 20\" renforcée pour abaisser le centre de gravité.",
            "key_specs": {
                "discipline": "Cargo VAE",
                "taille_roue": "26\" AV / 20\" AR",
                "transmission": "1x8v",
                "freinage": "Disque hydraulique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "32.0 kg",
                "assistance": "Électrique (VAE)",
                "couple_moteur": "58 Nm",
                "batterie": "672 Wh"
            },
            "tags": ["Cargo Longtail", "170 kg charge", "VAE", "672 Wh", "2 enfants", "Gâchette 6km/h"],
            "specs": [
                {
                    "group": "Assistance & Capacité",
                    "items": [
                        {"label": "Moteur", "value": "Roue arrière Brushless 48V, 250W nominal, couple 58 Nm, capteur de couple"},
                        {"label": "Batterie", "value": "Samsung 672 Wh (48V, 14 Ah) — autonomie 50 à 90 km"},
                        {"label": "Charge maximale", "value": "170 kg hors vélo (80 kg porte-bagages AR + 10 kg panier AV)"},
                        {"label": "Aide au démarrage", "value": "Gâchette au guidon jusqu'à 6 km/h"}
                    ]
                },
                {
                    "group": "Transmission & Freinage",
                    "items": [
                        {"label": "Transmission", "value": "Microshift 8 vitesses (cassette 11-28, plateau 42T)"},
                        {"label": "Freins", "value": "Tektro hydrauliques disques 180 mm AV / 180 mm AR (capteur coupure moteur)"},
                        {"label": "Pneus", "value": "CST Cargo renforcés 26x2.15 AV / 20x2.15 AR"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4319501", "size": "Unique (155-195 cm)", "color": "Vert Sauge", "ean": "3608439605831", "price": 2799.99, "weight": "32.0 kg"},
                {"article_code": "4319502", "size": "Unique (155-195 cm)", "color": "Beige Crème", "ean": "3608439605832", "price": 2799.99, "weight": "32.0 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8325111", "relation": "Plaquettes frein"},
                {"target_model_code": "8331481", "relation": "Antivol U 920 ART2"},
                {"target_model_code": "8735625", "relation": "Antivol chaîne 900 L"}
            ]
        },
        {
            "model_code": "8549669",
            "name": "Vélo de Ville Rapide ELOPS SPEED 900 Gris Foncé",
            "brand": "ELOPS",
            "category": "Vélos",
            "subcategory": "Ville / Vélotaf",
            "price": 449.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 745,
            "summary": "Vélotaf nerveux 11,6 kg, cadre alu rigide, monoplateau 8v, freins à disques mécaniques et éclairages LED rechargeables intégrés.",
            "description": "Taillé pour la jungle urbaine : agile, léger et sans fioritures. Garde-boue fins, pneus 700x32 avec bande réfléchissante et éclairage avant/arrière intégré au cintre et à la tige de selle.",
            "key_specs": {
                "discipline": "Ville / Vélotaf",
                "taille_roue": "700c",
                "transmission": "1x8v",
                "freinage": "Disque mécanique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "11.6 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Vélotaf", "11.6 kg", "1x8v", "Disque méca", "700x32"],
            "specs": [
                {
                    "group": "Caractéristiques clés",
                    "items": [
                        {"label": "Cadre & Fourche", "value": "Aluminium 6061 rigide, position semi-sportive 60°"},
                        {"label": "Transmission", "value": "Shimano Altus 1x8v (plateau 44T, cassette 11-34)"},
                        {"label": "Freins", "value": "Tektro TBD68 disques mécaniques 160 mm"},
                        {"label": "Pneus", "value": "700x32c skinwall anti-crevaison (ETRTO 32-622)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4098101", "size": "M (160-170 cm)", "color": "Gris Foncé", "ean": "3608439549601", "price": 449.99, "weight": "11.4 kg"},
                {"article_code": "4098102", "size": "L (170-185 cm)", "color": "Gris Foncé", "ean": "3608439549602", "price": 449.99, "weight": "11.6 kg"},
                {"article_code": "4098103", "size": "XL (185-200 cm)", "color": "Gris Foncé", "ean": "3608439549603", "price": 449.99, "weight": "11.9 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8311108", "relation": "Chambre à air 700x25-32"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"},
                {"target_model_code": "8331481", "relation": "Antivol U 920 ART2"}
            ]
        },
        {
            "model_code": "8577925",
            "name": "Vélo Tout Chemin RIVERSIDE 500 Bleu Pétrole",
            "brand": "RIVERSIDE",
            "category": "Vélos",
            "subcategory": "VTC",
            "price": 349.99,
            "is_new": False,
            "status": "active",
            "rating": 4.5,
            "review_count": 1420,
            "summary": "VTC polyvalent routes & chemins stabilisés, monoplateau 9v (11-36), fourche suspendue 63 mm et freins à disques mécaniques.",
            "description": "Best-seller des balades mixtes route/voie verte. Cadre aluminium mixte à enjambement facile, passage de vitesses intuitif mono-gâchette 9 vitesses.",
            "key_specs": {
                "discipline": "VTC",
                "taille_roue": "28\" / 700c",
                "transmission": "1x9v",
                "freinage": "Disque mécanique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "14.1 kg",
                "assistance": "Musculaire"
            },
            "tags": ["VTC", "1x9v", "Disque méca", "Fourche 63mm"],
            "specs": [
                {
                    "group": "Caractéristiques techniques",
                    "items": [
                        {"label": "Cadre", "value": "Aluminium 6061 mixte, garantie à vie"},
                        {"label": "Fourche", "value": "Ressort 63 mm réglable"},
                        {"label": "Transmission", "value": "Btwin / Microshift 1x9v (plateau 36T, cassette 11-36)"},
                        {"label": "Freins", "value": "Disques mécaniques Hayes MX5 / Tektro 160 mm"},
                        {"label": "Pneus", "value": "Btwin Trekking Hybrid 700x38 (ETRTO 38-622)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4177901", "size": "S (150-165 cm)", "color": "Bleu Pétrole", "ean": "3608439577901", "price": 349.99, "weight": "13.9 kg"},
                {"article_code": "4177902", "size": "M (166-177 cm)", "color": "Bleu Pétrole", "ean": "3608439577902", "price": 349.99, "weight": "14.1 kg"},
                {"article_code": "4177903", "size": "L (178-189 cm)", "color": "Bleu Pétrole", "ean": "3608439577903", "price": 349.99, "weight": "14.4 kg"},
                {"article_code": "4177904", "size": "XL (190-201 cm)", "color": "Bleu Pétrole", "ean": "3608439577904", "price": 349.99, "weight": "14.7 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8386920", "relation": "Pneu Marathon Plus 700x38"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"},
                {"target_model_code": "8364376", "relation": "Porte-bagages 500"}
            ]
        },
        {
            "model_code": "8615468",
            "name": "Vélo Pliant FOLD 560 Aluminium 20\" 9v Bleu Nuit",
            "brand": "BTWIN",
            "category": "Vélos",
            "subcategory": "Vélo Pliant",
            "price": 599.99,
            "is_new": True,
            "status": "active",
            "rating": 4.7,
            "review_count": 211,
            "summary": "Pliant alu léger 12,2 kg pliable en 15 secondes, transmission Shimano Sora 9v, pneus Schwalbe Big Apple et garde-boue.",
            "description": "Conçu pour l'intermodalité train/voiture/camping-car avec un vrai rendement routier grâce à son cadre alu léger, ses 9 vitesses Shimano Sora et son aimant de verrouillage plié.",
            "key_specs": {
                "discipline": "Pliant",
                "taille_roue": "20\"",
                "transmission": "1x9v",
                "freinage": "V-Brake",
                "materiau_cadre": "Aluminium 6061",
                "poids": "12.2 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Pliant 20\"", "12.2 kg", "Sora 9v", "Intermodal"],
            "specs": [
                {
                    "group": "Pliage & Composants",
                    "items": [
                        {"label": "Dimensions plié", "value": "L 78 x H 66 x l 34 cm (pliage latéral 15 s)"},
                        {"label": "Transmission", "value": "Shimano Sora 9 vitesses, plateau 52T, cassette 11-28"},
                        {"label": "Freins", "value": "Étriers V-Brake aluminium"},
                        {"label": "Pneus", "value": "Schwalbe Big Apple 20 x 2.00 anti-crevaison (ETRTO 50-406)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4361501", "size": "Unique (145-195 cm)", "color": "Bleu Nuit", "ean": "3608439615461", "price": 599.99, "weight": "12.2 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8331481", "relation": "Antivol U 920 ART2"}
            ]
        },
        {
            "model_code": "8550466",
            "name": "VTT Enfant ROCKRIDER ST 500 24\" (9-12 ans) Jaune Fluo",
            "brand": "ROCKRIDER",
            "category": "Vélos",
            "subcategory": "Vélo Enfant",
            "price": 279.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 1150,
            "summary": "VTT 24\" pour enfants 135-150 cm : 18 vitesses poignées tournantes, fourche suspendue 50 mm, freins V-Brake adaptés petites mains.",
            "description": "Idéal pour les premiers vrais sentiers VTT. Leviers de freins rapprochés du cintre pour les mains d'enfants, protège-dérailleur inclus.",
            "key_specs": {
                "discipline": "Enfant 24\"",
                "taille_roue": "24\"",
                "transmission": "3x6v",
                "freinage": "V-Brake",
                "materiau_cadre": "Acier Hi-Ten",
                "poids": "13.9 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Enfant 24\"", "9-12 ans", "18v", "V-Brake"],
            "specs": [
                {
                    "group": "Caractéristiques Enfant",
                    "items": [
                        {"label": "Taille cycliste", "value": "135 à 150 cm (9 à 12 ans)"},
                        {"label": "Transmission", "value": "3x6 vitesses poignées tournantes"},
                        {"label": "Fourche", "value": "Suspendue 50 mm"},
                        {"label": "Pneus", "value": "24 x 1.95 crampons latéraux (valve Schrader)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4155001", "size": "24\" (9-12 ans)", "color": "Jaune Fluo", "ean": "3608439550461", "price": 279.99, "weight": "13.9 kg"},
                {"article_code": "4155002", "size": "24\" (9-12 ans)", "color": "Noir / Bleu", "ean": "3608439550462", "price": 279.99, "weight": "13.9 kg"}
            ],
            "auto_compatibles": []
        },
        # --- DEUX CLASSIQUES ARCHIVÉS / FIN DE SÉRIE (SAV ATELIER) ---
        {
            "model_code": "8350582",
            "name": "VTT ROCKRIDER 520 27,5\" Noir (Ancien Modèle SAV)",
            "brand": "BTWIN",
            "category": "Vélos",
            "subcategory": "VTT Randonnée",
            "price": 299.99,
            "is_new": False,
            "status": "archived",
            "rating": 4.5,
            "review_count": 3240,
            "summary": "[ARCHIVÉ / FIN DE SÉRIE] Grand classique SAV atelier : VTT 27,5\" 3x8v SRAM X3, freins disques mécaniques Hayes MX5 / Tektro.",
            "description": "Modèle historique très fréquent en atelier SAV. Boîtier carré 68 mm, dérailleur SRAM X3 8v (tirage 1:1 incompatible Shimano), freins mécaniques disques 160 mm 6 trous, chambres 27,5\" Schrader.",
            "key_specs": {
                "discipline": "VTT Randonnée",
                "taille_roue": "27.5\"",
                "transmission": "3x8v",
                "freinage": "Disque mécanique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "14.3 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Archivé SAV", "27.5\"", "SRAM X3 8v", "Hayes MX5", "Atelier"],
            "specs": [
                {
                    "group": "Repères Atelier SAV",
                    "items": [
                        {"label": "Transmission", "value": "SRAM X3 3x8v (ATTENTION : ratio tirage SRAM 1:1, ne pas mixer avec shifter Shimano)"},
                        {"label": "Boîtier pédalier", "value": "Axe carré BSA 68x122,5 mm"},
                        {"label": "Freins", "value": "Hayes MX5 ou Tektro mécanique 160 mm 6 trous"},
                        {"label": "Chambres / Pneus", "value": "27,5 x 2.00 valve Schrader (Réf. 8311104)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2046831", "size": "M (165-174 cm)", "color": "Noir", "ean": "3608439350581", "price": 299.99, "weight": "14.3 kg", "status": "archived"},
                {"article_code": "2046832", "size": "L (175-184 cm)", "color": "Noir", "ean": "3608439350582", "price": 299.99, "weight": "14.5 kg", "status": "archived"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8311104", "relation": "Chambre à air 27.5\" Schrader"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"}
            ]
        },
        {
            "model_code": "8502354",
            "name": "Vélo de Route Cyclotourisme RC 500 Disque Sora 9v (Ancien Modèle)",
            "brand": "TRIBAN",
            "category": "Vélos",
            "subcategory": "Vélo de Route",
            "price": 699.99,
            "is_new": False,
            "status": "archived",
            "rating": 4.6,
            "review_count": 1820,
            "summary": "[ARCHIVÉ / FIN DE SÉRIE] Classique vélotaf/route : Shimano Sora R3000 2x9v, disques mécaniques Promax DSK-300R, jantes QR 9 mm.",
            "description": "Très présent en révision atelier. Dégagement pneu max 36 mm, étriers Promax DSK-300R (plaquettes type Avid BB5), axes à serrage rapide QR.",
            "key_specs": {
                "discipline": "Route",
                "taille_roue": "700c",
                "transmission": "2x9v",
                "freinage": "Disque mécanique",
                "materiau_cadre": "Aluminium 6061",
                "poids": "10.6 kg",
                "assistance": "Musculaire"
            },
            "tags": ["Archivé SAV", "Sora 9v", "Promax", "700c"],
            "specs": [
                {
                    "group": "Repères Atelier SAV",
                    "items": [
                        {"label": "Transmission", "value": "Shimano Sora R3000 2x9v (50/34, cassette 11-32)"},
                        {"label": "Freins", "value": "Promax DSK-300R mécanique 160 mm 6 trous"},
                        {"label": "Pneus d'origine", "value": "Triban Protect 700x28c (max 36 mm sans garde-boue)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2570231", "size": "M (173-181 cm)", "color": "Noir", "ean": "3608439502351", "price": 699.99, "weight": "10.6 kg", "status": "archived"},
                {"article_code": "2570232", "size": "L (181-189 cm)", "color": "Noir", "ean": "3608439502352", "price": 699.99, "weight": "10.8 kg", "status": "archived"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8311108", "relation": "Chambre à air 700x25-32"},
                {"target_model_code": "8604321", "relation": "Disque 160 mm 6 trous"},
                {"target_model_code": "8386998", "relation": "Pneu 700x28"}
            ]
        },

        # =====================================================================
        # 2. PIÈCES DÉTACHÉES (Freinage, Transmission, Pneus/Chambres, SAV)
        # =====================================================================
        {
            "model_code": "8325111",
            "name": "Plaquettes de Frein à Disque Organiques Shimano B05S / Tektro",
            "brand": "BTWIN",
            "category": "Pièces détachées",
            "subcategory": "Freinage",
            "price": 9.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 960,
            "summary": "La référence atelier n°1 ! Plaquettes organiques (résine) format large Shimano B01S/B03S/B05S, Tektro Auriga/M275/M276, TRP HY/RD.",
            "description": "Garniture organique offrant un mordant immédiat à froid et un fonctionnement silencieux. Vendues par paire avec ressort et goupille fendue. Indispensable pour la majorité des VTT EXPL/ST, VAE Elops/LD/R500E et Gravel TRP HY/RD.",
            "key_specs": {
                "type_piece": "Plaquettes frein",
                "standard": "Shimano B05S / Tektro E10.11",
                "garniture": "Organique (Résine)"
            },
            "tags": ["B05S", "Tektro", "TRP HY/RD", "Organique", "Top SAV"],
            "specs": [
                {
                    "group": "Compatibilités Freins",
                    "items": [
                        {"label": "Shimano", "value": "MT200, MT400, MT500, M315, M355, M375, M395, M446, M486, M525, TX805"},
                        {"label": "Tektro / TRP", "value": "HD-M275, HD-M276, HD-M285, Auriga, Draco, Orion, TRP HY/RD, Spyre"},
                        {"label": "Rodage conseillé", "value": "20 freinages progressifs sur sol sec de 25 à 5 km/h"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1849302", "size": "1 paire + ressort", "color": "Résine", "ean": "3608439325111", "price": 9.99, "weight": "24 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8607120", "relation": "Plaquettes frein"},
                {"target_model_code": "8582845", "relation": "Plaquettes frein"},
                {"target_model_code": "8587697", "relation": "Plaquettes frein"},
                {"target_model_code": "8605298", "relation": "Plaquettes frein"},
                {"target_model_code": "8605830", "relation": "Plaquettes frein"}
            ]
        },
        {
            "model_code": "8521940",
            "name": "Plaquettes de Frein à Disque SRAM Level / Avid Elixir Organiques",
            "brand": "SRAM",
            "category": "Pièces détachées",
            "subcategory": "Freinage",
            "price": 17.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 230,
            "summary": "Plaquettes organiques support acier pour étriers SRAM Level, Level T, Level TL, DB1/DB3/DB5 et Avid Elixir.",
            "description": "Garniture organique silencieuse à rodage rapide, livrée avec ressort et axe de maintien.",
            "key_specs": {
                "type_piece": "Plaquettes frein",
                "standard": "SRAM Level / Elixir",
                "garniture": "Organique (Acier)"
            },
            "tags": ["SRAM Level", "Elixir", "Organique", "XC"],
            "specs": [
                {
                    "group": "Compatibilités",
                    "items": [
                        {"label": "Étriers compatibles", "value": "SRAM Level, Level T, Level TL, Level TLM (ancien), DB1/3/5, Avid Elixir 1/3/5/7/9"},
                        {"label": "Vélos Decathlon", "value": "Rockrider XC 100 / XC 500 / Race 740 / AM 100"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2704811", "size": "1 paire + ressort", "color": "Noir", "ean": "0710845698201", "price": 17.99, "weight": "26 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8731671", "relation": "Plaquettes SRAM Level"}
            ]
        },
        {
            "model_code": "8658120",
            "name": "Plaquettes de Frein Route/Gravel Shimano L05A-RF Résine à Ailettes",
            "brand": "SHIMANO",
            "category": "Pièces détachées",
            "subcategory": "Freinage",
            "price": 22.99,
            "is_new": True,
            "status": "active",
            "rating": 4.8,
            "review_count": 145,
            "summary": "Plaquettes route/gravel Ice-Tech à ailettes de refroidissement pour Shimano Tiagra R4770, 105 R7070/R7170, Ultegra, GRX.",
            "description": "Nouvelle formule L05A (+40% de longévité par rapport à L03A) avec ailettes aluminium dissipant la chaleur en descente de col.",
            "key_specs": {
                "type_piece": "Plaquettes frein",
                "standard": "Shimano L05A / K05S Flat Mount",
                "garniture": "Résine Ice-Tech"
            },
            "tags": ["L05A", "Route/Gravel", "Flat Mount", "Ice-Tech", "105/GRX/Tiagra"],
            "specs": [
                {
                    "group": "Compatibilités",
                    "items": [
                        {"label": "Étriers", "value": "BR-R4770, BR-R7070, BR-R7170, BR-R8070, BR-R8170, BR-RX400, BR-RX810"},
                        {"label": "Équivalent sans ailettes", "value": "Shimano K05S-RX"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4411805", "size": "1 paire + ressort", "color": "Noir / Alu", "ean": "4550170327446", "price": 22.99, "weight": "22 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8668512", "relation": "Plaquettes Shimano L05A"}
            ]
        },
        {
            "model_code": "8604321",
            "name": "Disque de Frein 160 mm Fixation 6 Trous Acier",
            "brand": "BTWIN",
            "category": "Pièces détachées",
            "subcategory": "Freinage",
            "price": 12.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 410,
            "summary": "Disque universel Ø 160 mm fixation 6 trous ISO, livré avec 6 vis Torx T25 pré-enduites de frein-filet.",
            "description": "Compatible freins mécaniques et hydrauliques, plaquettes organiques et semi-métalliques. Épaisseur neuve 1,8 mm (remplacement à 1,5 mm).",
            "key_specs": {
                "type_piece": "Disque frein",
                "diametre": "160 mm",
                "fixation": "6 trous (ISO)"
            },
            "tags": ["160 mm", "6 trous", "Torx T25", "Couple 6 Nm"],
            "specs": [
                {
                    "group": "Spécifications Atelier",
                    "items": [
                        {"label": "Diamètre", "value": "160 mm"},
                        {"label": "Fixation", "value": "6 trous (entraxe 44 mm), 6 vis T25 incluses"},
                        {"label": "Couple de serrage", "value": "5 à 6 Nm (serrage en étoile)"},
                        {"label": "Épaisseur mini", "value": "1,5 mm (neuf 1,8 mm)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4260416", "size": "160 mm", "color": "Acier", "ean": "3608439604316", "price": 12.99, "weight": "135 g"},
                {"article_code": "4260418", "size": "180 mm", "color": "Acier", "ean": "3608439604318", "price": 15.99, "weight": "162 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8607120", "relation": "Disque 160/180 mm 6 trous"},
                {"target_model_code": "8582845", "relation": "Disque 160 mm 6 trous"},
                {"target_model_code": "8587697", "relation": "Disque 160 mm 6 trous"}
            ]
        },
        {
            "model_code": "8640215",
            "name": "Patte de Dérailleur Axe Traversant ROCKRIDER EXPL / E-EXPL",
            "brand": "ROCKRIDER",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 14.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 88,
            "summary": "Patte fusible aluminium CNC pour cadres Rockrider Boost 12x148 mm (gammes EXPL 540, EXPL 700, E-EXPL 500/520 S).",
            "description": "Pièce de sécurité indispensable en atelier et dans le sac à dos : conçue pour céder avant le cadre ou le dérailleur en cas de choc latéral.",
            "key_specs": {
                "type_piece": "Patte de dérailleur",
                "standard": "Boost 12x148 Rockrider EXPL"
            },
            "tags": ["Patte fusible", "EXPL", "E-EXPL", "Boost 12x148", "SAV"],
            "specs": [
                {
                    "group": "Compatibilités Atelier",
                    "items": [
                        {"label": "Cadres compatibles", "value": "Rockrider EXPL 540, EXPL 700, E-EXPL 500 S, E-EXPL 520 S"},
                        {"label": "Visserie", "value": "Vis M4 fournie — couple max 3 Nm"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4384015", "size": "Unique", "color": "Noir", "ean": "3608439640215", "price": 14.99, "weight": "18 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8607120", "relation": "Patte de dérailleur"},
                {"target_model_code": "8667851", "relation": "Patte de dérailleur"}
            ]
        },
        {
            "model_code": "8661209",
            "name": "Patte de Dérailleur Route Carbone VAN RYSEL NCR / EDR CF",
            "brand": "VAN RYSEL",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 16.99,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 42,
            "summary": "Patte de dérailleur arrière pour cadres carbone axe traversant 12x142 mm Van Rysel NCR CF et EDR CF Disque.",
            "description": "Aluminium usiné CNC haute précision pour un indexage impeccable en 10, 11 et 12 vitesses.",
            "key_specs": {
                "type_piece": "Patte de dérailleur",
                "standard": "Van Rysel 12x142"
            },
            "tags": ["Patte fusible", "NCR CF", "EDR CF", "Route"],
            "specs": [
                {
                    "group": "Compatibilités",
                    "items": [
                        {"label": "Cadres", "value": "Van Rysel NCR CF, EDR CF Disque (12x142 mm)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4456109", "size": "Unique", "color": "Noir", "ean": "3608439661209", "price": 16.99, "weight": "16 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8668512", "relation": "Patte de dérailleur"}
            ]
        },
        {
            "model_code": "8311102",
            "name": "Chambre à Air 29 x 1.9 à 2.5 Valve Presta 48 mm",
            "brand": "BTWIN",
            "category": "Pièces détachées",
            "subcategory": "Pneus & Chambres",
            "price": 4.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 2150,
            "summary": "Chambre butyl 29\" (ETRTO 48-622 à 62-622), valve Presta 48 mm filetée avec obus démontable.",
            "description": "Standard pour tous les VTT 29\" Rockrider XC, EXPL et E-EXPL en valve Presta.",
            "key_specs": {
                "type_piece": "Chambre à air",
                "taille_roue": "29\"",
                "etrto": "48/62-622",
                "valve": "Presta 48 mm"
            },
            "tags": ["29\"", "Presta 48mm", "ETRTO 622", "VTT"],
            "specs": [
                {
                    "group": "Dimensions",
                    "items": [
                        {"label": "Sections compatibles", "value": "29 x 1.90 à 29 x 2.50 (ETRTO 48-622 à 62-622)"},
                        {"label": "Valve", "value": "Presta 48 mm (fine), écrou de serrage inclus"},
                        {"label": "Épaisseur butyl", "value": "0,9 mm"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1764201", "size": "1 unité (29\" Presta)", "color": "Noir", "ean": "3608439311102", "price": 4.99, "weight": "225 g"},
                {"article_code": "1764202", "size": "Lot de 2 (29\" Presta)", "color": "Noir", "ean": "3608439311126", "price": 7.99, "weight": "450 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8607120", "relation": "Chambre à air 29\""},
                {"target_model_code": "8731671", "relation": "Chambre à air 29\""},
                {"target_model_code": "8667851", "relation": "Chambre à air 29\""}
            ]
        },
        {
            "model_code": "8311104",
            "name": "Chambre à Air 27,5 x 1.9 à 2.5 Valve Schrader 48 mm",
            "brand": "BTWIN",
            "category": "Pièces détachées",
            "subcategory": "Pneus & Chambres",
            "price": 4.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 1980,
            "summary": "Chambre butyl 27,5\" (ETRTO 48-584 à 62-584) à grosse valve Schrader 48 mm pour VTT ST 100 / ST 520 / ST 530.",
            "description": "Gonflable directement en station-service ou avec pompe standard Schrader.",
            "key_specs": {
                "type_piece": "Chambre à air",
                "taille_roue": "27.5\"",
                "etrto": "48/62-584",
                "valve": "Schrader 48 mm"
            },
            "tags": ["27.5\"", "Schrader", "ETRTO 584", "VTT"],
            "specs": [
                {
                    "group": "Dimensions",
                    "items": [
                        {"label": "Sections compatibles", "value": "27,5 x 1.90 à 2.50 (ETRTO 48-584 à 62-584)"},
                        {"label": "Valve", "value": "Schrader 48 mm (grosse valve type auto)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1764241", "size": "1 unité (27.5\" Schrader)", "color": "Noir", "ean": "3608439311104", "price": 4.99, "weight": "210 g"},
                {"article_code": "1764242", "size": "Lot de 2 (27.5\" Schrader)", "color": "Noir", "ean": "3608439311140", "price": 7.99, "weight": "420 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8582845", "relation": "Chambre à air 27.5\""},
                {"target_model_code": "8350582", "relation": "Chambre à air 27.5\""}
            ]
        },
        {
            "model_code": "8311108",
            "name": "Chambre à Air Route 700 x 25 à 32 Valve Presta 48 mm / 60 mm",
            "brand": "BTWIN",
            "category": "Pièces détachées",
            "subcategory": "Pneus & Chambres",
            "price": 4.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 1640,
            "summary": "Chambre route/vélotaf 700x25c à 700x32c (ETRTO 25/32-622), disponible en valve Presta 48 mm et 60 mm (jantes hautes).",
            "description": "Idéale pour tous les vélos de route Van Rysel / Triban et vélotaf Elops Speed.",
            "key_specs": {
                "type_piece": "Chambre à air",
                "taille_roue": "700c",
                "etrto": "25/32-622",
                "valve": "Presta 48/60 mm"
            },
            "tags": ["700x25-32", "Presta", "Route", "Vélotaf"],
            "specs": [
                {
                    "group": "Dimensions",
                    "items": [
                        {"label": "Sections compatibles", "value": "700x25c, 700x28c, 700x30c, 700x32c (ETRTO 25-622 à 32-622)"},
                        {"label": "Longueurs valve", "value": "48 mm (jante standard) ou 60 mm (jante profilée > 35 mm)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1764281", "size": "Presta 48 mm (x1)", "color": "Noir", "ean": "3608439311108", "price": 4.99, "weight": "125 g"},
                {"article_code": "1764282", "size": "Presta 60 mm (x1)", "color": "Noir", "ean": "3608439311188", "price": 5.99, "weight": "130 g"},
                {"article_code": "1764283", "size": "Presta 48 mm (Lot de 2)", "color": "Noir", "ean": "3608439311195", "price": 7.99, "weight": "250 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8668512", "relation": "Chambre à air 700c"},
                {"target_model_code": "8529300", "relation": "Chambre à air 700c"},
                {"target_model_code": "8549669", "relation": "Chambre à air 700c"},
                {"target_model_code": "8502354", "relation": "Chambre à air 700c"}
            ]
        },
        {
            "model_code": "8647582",
            "name": "Pneu VTT ROCKRIDER GRIP 500 29 x 2.40 Tubeless Ready",
            "brand": "ROCKRIDER",
            "category": "Pièces détachées",
            "subcategory": "Pneus & Chambres",
            "price": 34.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 312,
            "summary": "Pneu All-Mountain / VTTAE 29x2.40 (ETRTO 60-622) tringles souples, carcasse 60 TPI renforcée et gomme bi-densité.",
            "description": "Excellente accroche sur terrain meuble, racines et rochers humides. Homologué E-Bike ready pour VTT électriques.",
            "key_specs": {
                "type_piece": "Pneu VTT",
                "taille_roue": "29\"",
                "etrto": "60-622",
                "tubeless": "Tubeless Ready"
            },
            "tags": ["29x2.40", "Tubeless Ready", "E-Bike Ready", "Tringles souples"],
            "specs": [
                {
                    "group": "Caractéristiques Pneu",
                    "items": [
                        {"label": "ETRTO", "value": "60-622 (29 x 2.40)"},
                        {"label": "Tringles", "value": "Souples (Aramide), montage Tubeless Ready ou chambre"},
                        {"label": "Carcasse", "value": "60 TPI + renfort flancs"},
                        {"label": "Pression conseillée", "value": "1,6 à 2,8 bars"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4397581", "size": "29 x 2.40", "color": "Noir", "ean": "3608439647581", "price": 34.99, "weight": "960 g"},
                {"article_code": "4397582", "size": "29 x 2.40", "color": "Flancs Beiges (Tanwall)", "ean": "3608439647582", "price": 36.99, "weight": "960 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8667851", "relation": "Pneu d'origine E-EXPL"},
                {"target_model_code": "8607120", "relation": "Pneu 29\" compatible"}
            ]
        },
        {
            "model_code": "8386920",
            "name": "Pneu Ville / VTC / VAE SCHWALBE MARATHON PLUS 700x38 (40-622)",
            "brand": "SCHWALBE",
            "category": "Pièces détachées",
            "subcategory": "Pneus & Chambres",
            "price": 39.99,
            "previous_price": 42.99,
            "price_delta": -3.0,
            "is_new": False,
            "status": "active",
            "rating": 4.9,
            "review_count": 1240,
            "summary": "La référence absolue anti-crevaison : sous-couche SmartGuard 5 mm, bande réfléchissante, homologué VAE ECE-R75 (50 km/h).",
            "description": "Recommandation n°1 en rayon pour les vélotafeurs et propriétaires de VAE qui veulent oublier les crevaisons (verre, punaises, épines).",
            "key_specs": {
                "type_piece": "Pneu Ville/VTC",
                "taille_roue": "700c / 28\"",
                "etrto": "40-622",
                "protection": "SmartGuard 5 mm (Niveau 7/7)"
            },
            "tags": ["Increvable", "SmartGuard 5mm", "VAE E-50", "40-622", "Top Vente"],
            "specs": [
                {
                    "group": "Caractéristiques Techniques",
                    "items": [
                        {"label": "ETRTO", "value": "40-622 (700 x 38c / 28 x 1.50)"},
                        {"label": "Protection", "value": "SmartGuard 5 mm caoutchouc hautement élastique (niveau 7/7)"},
                        {"label": "Pression", "value": "3,5 à 6,0 bars"},
                        {"label": "Conseil montage atelier", "value": "Tringles rigides serrées : utiliser un démonte-pneu solide et bien centrer la tringle au fond de jante"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2198401", "size": "700x38 (40-622)", "color": "Noir / Bande réflex", "ean": "4026495720670", "price": 39.99, "weight": "960 g"},
                {"article_code": "2198402", "size": "700x35 (37-622)", "color": "Noir / Bande réflex", "ean": "4026495720656", "price": 38.99, "weight": "900 g"},
                {"article_code": "2198403", "size": "26x1.75 (47-559)", "color": "Noir / Bande réflex", "ean": "4026495720533", "price": 39.99, "weight": "995 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8605298", "relation": "Pneu compatible LD 920 E"},
                {"target_model_code": "8577925", "relation": "Pneu compatible Riverside 500"}
            ]
        },
        {
            "model_code": "8386998",
            "name": "Pneu Route MICHELIN LITHION 3 700 x 28c Tringles Souples",
            "brand": "MICHELIN",
            "category": "Pièces détachées",
            "subcategory": "Pneus & Chambres",
            "price": 24.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 530,
            "summary": "Pneu entraînement route endurant 700x28c (ETRTO 28-622), carcasse 3x60 TPI et grip renforcé sur route mouillée.",
            "description": "Excellent compromis rendement, grip humide et longévité pour l'entraînement quotidien sur route.",
            "key_specs": {
                "type_piece": "Pneu Route",
                "taille_roue": "700c",
                "etrto": "28-622"
            },
            "tags": ["Route", "700x28c", "Souple", "60 TPI"],
            "specs": [
                {
                    "group": "Caractéristiques",
                    "items": [
                        {"label": "ETRTO", "value": "28-622 (700 x 28c)"},
                        {"label": "Pression", "value": "5,0 à 7,5 bars"},
                        {"label": "Carcasse", "value": "3x60 TPI, tringles souples"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2248101", "size": "700x25c (25-622)", "color": "Noir", "ean": "3528701829315", "price": 23.99, "weight": "225 g"},
                {"article_code": "2248102", "size": "700x28c (28-622)", "color": "Noir", "ean": "3528701829322", "price": 24.99, "weight": "255 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8668512", "relation": "Pneu route 700x28"},
                {"target_model_code": "8529300", "relation": "Pneu route 700x28"}
            ]
        },
        {
            "model_code": "8542610",
            "name": "Chaîne Vélo 10 Vitesses KMC X10 (114 Maillons + Attache Rapide)",
            "brand": "KMC",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 21.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 620,
            "summary": "Chaîne 10v universelle Shimano / SRAM / Microshift / Campagnolo, non directionnelle, livrée avec maillon rapide MissingLink 10.",
            "description": "Traitement anti-étirement Double X-Durability. Se monte indifféremment sur VTT 10v (Deore, Advent X) et Route 10v (Tiagra).",
            "key_specs": {
                "type_piece": "Chaîne",
                "transmission": "10 vitesses"
            },
            "tags": ["10v", "MissingLink", "Shimano/SRAM/Microshift", "114 maillons"],
            "specs": [
                {
                    "group": "Spécifications Atelier",
                    "items": [
                        {"label": "Dimensions", "value": "1/2\" x 11/128\", largeur axe 5,88 mm, 114 maillons"},
                        {"label": "Attache rapide", "value": "KMC MissingLink CL559R (réutilisable ou non selon lot)"},
                        {"label": "Seuil de remplacement", "value": "0,75 % au testeur d'usure (Réf. 8351086)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2845110", "size": "10v — 114 maillons", "color": "Argent / Gris", "ean": "4715575890388", "price": 21.99, "weight": "268 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8607120", "relation": "Chaîne 10v"},
                {"target_model_code": "8667851", "relation": "Chaîne 10v"},
                {"target_model_code": "8668512", "relation": "Chaîne 10v"}
            ]
        },
        {
            "model_code": "8542611",
            "name": "Chaîne Vélo 11 Vitesses KMC X11 (118 Maillons + Attache Rapide)",
            "brand": "KMC",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 26.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 445,
            "summary": "Chaîne 11v universelle compatible Shimano 105/Ultegra/SLX/XT, SRAM 11v et Campagnolo, attache rapide incluse.",
            "description": "118 maillons permettant le montage aussi bien sur route 50/34 que sur VTT monoplateau grandes cassettes.",
            "key_specs": {
                "type_piece": "Chaîne",
                "transmission": "11 vitesses"
            },
            "tags": ["11v", "MissingLink", "118 maillons", "Route & VTT"],
            "specs": [
                {
                    "group": "Spécifications Atelier",
                    "items": [
                        {"label": "Dimensions", "value": "1/2\" x 11/128\", largeur axe 5,65 mm, 118 maillons"},
                        {"label": "Seuil de remplacement", "value": "0,5 % à 0,75 % (recommandé à 0,5% pour préserver la cassette 11v)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2845111", "size": "11v — 118 maillons", "color": "Argent / Noir", "ean": "4715575890425", "price": 26.99, "weight": "266 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8529300", "relation": "Chaîne 11v"},
                {"target_model_code": "8587697", "relation": "Chaîne 11v"}
            ]
        },
        {
            "model_code": "8652112",
            "name": "Chaîne VTT 12 Vitesses SRAM GX EAGLE (126 Maillons + PowerLock)",
            "brand": "SRAM",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 32.99,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 310,
            "summary": "Chaîne 12v SRAM Eagle (NX, GX, X01, XX1), 126 maillons, axes pleins chromés et PowerLock 12v inclus.",
            "description": "Optimisée pour les cassettes 10-50 et 10-52 SRAM Eagle. Attention : attache rapide PowerLock 12v à usage unique et directionnelle (flèche dans le sens de rotation).",
            "key_specs": {
                "type_piece": "Chaîne",
                "transmission": "12 vitesses"
            },
            "tags": ["12v", "SRAM Eagle", "126 maillons", "PowerLock"],
            "specs": [
                {
                    "group": "Spécifications Atelier",
                    "items": [
                        {"label": "Compatibilité", "value": "Tous groupes VTT SRAM Eagle 12v (SX, NX, GX, X01, XX1)"},
                        {"label": "Seuil d'usure", "value": "Remplacement impératif à 0,5 %"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4402112", "size": "12v — 126 maillons", "color": "Argent / Noir", "ean": "0710845804755", "price": 32.99, "weight": "270 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8731671", "relation": "Chaîne 12v"}
            ]
        },
        {
            "model_code": "8640990",
            "name": "Dérailleur Arrière VTT MICROSHIFT ADVENT X 10v avec Embrayage",
            "brand": "MICROSHIFT",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 59.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 95,
            "summary": "Dérailleur 10v robuste chape moyenne avec embrayage on/off anti-saut de chaîne, compatible cassette jusqu'à 48 dents.",
            "description": "ATTENTION ATELIER : ratio de tirage propriétaire Microshift Advent X (fonctionne uniquement avec manette Advent X 10v).",
            "key_specs": {
                "type_piece": "Dérailleur arrière",
                "transmission": "10 vitesses",
                "denture_max": "48T"
            },
            "tags": ["Advent X", "10v", "Embrayage", "48T", "Tirage spécifique"],
            "specs": [
                {
                    "group": "Technique & Compatibilité",
                    "items": [
                        {"label": "Tirage câble", "value": "Microshift Advent X uniquement (NON compatible Shimano/SRAM)"},
                        {"label": "Grand pignon max", "value": "46T à 48T"},
                        {"label": "Embrayage", "value": "À cliquet verrouillable On/Off"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4384990", "size": "10v Chape Moyenne", "color": "Noir", "ean": "4710495432106", "price": 59.99, "weight": "313 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8667851", "relation": "Dérailleur Advent X 10v"},
                {"target_model_code": "8640992", "relation": "Cassette Advent X 11-48"}
            ]
        },
        {
            "model_code": "8640992",
            "name": "Cassette VTT 10 Vitesses 11-48 MICROSHIFT ADVENT X (Corps HG)",
            "brand": "MICROSHIFT",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 49.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 112,
            "summary": "Cassette grande amplitude 11-48 dents 10 vitesses, montage standard Shimano HG (9/10/11v VTT), pignons acier renforcé E-Bike.",
            "description": "Idéale pour VTTAE et VTT monoplateau 10v grâce à sa robustesse sur corps de roue libre HG classique.",
            "key_specs": {
                "type_piece": "Cassette",
                "transmission": "10 vitesses",
                "etagement": "11-48T"
            },
            "tags": ["10v", "11-48T", "Corps HG", "E-Bike Ready"],
            "specs": [
                {
                    "group": "Spécifications",
                    "items": [
                        {"label": "Étagement", "value": "11-13-15-18-21-24-28-34-40-48"},
                        {"label": "Corps de roue libre", "value": "Shimano HG standard"},
                        {"label": "Couple écrou", "value": "40 Nm"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4384992", "size": "11-48 dents (10v)", "color": "Noir", "ean": "4710495432120", "price": 49.99, "weight": "424 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8667851", "relation": "Cassette 11-48 10v"},
                {"target_model_code": "8640990", "relation": "Dérailleur Advent X 10v"}
            ]
        },
        {
            "model_code": "8543115",
            "name": "Dérailleur Arrière Route SHIMANO 105 RD-R7000 GS 11v (Chape Moyenne)",
            "brand": "SHIMANO",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 54.99,
            "is_new": False,
            "status": "active",
            "rating": 4.9,
            "review_count": 210,
            "summary": "Dérailleur Shimano 105 R7000 Shadow RD chape moyenne (GS) acceptant les cassettes de 11-28 jusqu'à 11-34 dents.",
            "description": "Design Shadow RD profil bas protégeant le dérailleur. Compatible toutes manettes route Shimano 11v (105, Ultegra, Dura-Ace).",
            "key_specs": {
                "type_piece": "Dérailleur arrière",
                "transmission": "11 vitesses",
                "denture_max": "34T"
            },
            "tags": ["105 R7000", "11v", "Chape GS", "Max 34T"],
            "specs": [
                {
                    "group": "Spécifications",
                    "items": [
                        {"label": "Capacité totale", "value": "39 dents"},
                        {"label": "Cassette compatible", "value": "Grand pignon 28T à 34T"},
                        {"label": "Chape", "value": "GS (Moyenne)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2849115", "size": "11v Chape GS", "color": "Noir", "ean": "4524667890775", "price": 54.99, "weight": "232 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8529300", "relation": "Dérailleur 105 R7000"},
                {"target_model_code": "8587697", "relation": "Dérailleur 105 R7000"}
            ]
        },
        {
            "model_code": "8543118",
            "name": "Cassette Route 11 Vitesses SHIMANO 105 CS-R7000 11-32",
            "brand": "SHIMANO",
            "category": "Pièces détachées",
            "subcategory": "Transmission",
            "price": 52.99,
            "previous_price": 49.99,
            "price_delta": 3.0,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 390,
            "summary": "Cassette route/gravel Shimano 105 11v 11-32 (corps HG 11v route) pour grimper partout en souplesse.",
            "description": "Technologie Hyperglide pour un passage de vitesses fluide même en charge. Montage sur corps HG 11v route (nécessite chape GS).",
            "key_specs": {
                "type_piece": "Cassette",
                "transmission": "11 vitesses",
                "etagement": "11-32T"
            },
            "tags": ["105 R7000", "11v", "11-32T", "HG Route"],
            "specs": [
                {
                    "group": "Spécifications",
                    "items": [
                        {"label": "Étagement", "value": "11-12-13-14-16-18-20-22-25-28-32"},
                        {"label": "Couple écrou", "value": "40 Nm"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2849118", "size": "11-32 dents", "color": "Argent", "ean": "4524667886181", "price": 52.99, "weight": "320 g"},
                {"article_code": "2849119", "size": "11-28 dents", "color": "Argent", "ean": "4524667886174", "price": 49.99, "weight": "284 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8529300", "relation": "Cassette 11v 11-32"},
                {"target_model_code": "8587697", "relation": "Cassette 11v 11-32"}
            ]
        },

        # =====================================================================
        # 3. ACCESSOIRES (Antivols, Éclairage, Pompes, Porte-bagages, GPS)
        # =====================================================================
        {
            "model_code": "8331481",
            "name": "Antivol Vélo U 920 ART2 Haute Sécurité",
            "brand": "ELOPS",
            "category": "Accessoires",
            "subcategory": "Antivols",
            "price": 39.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 2650,
            "summary": "Antivol U acier cémenté Ø 13 mm, homologué ART2 et FUB 2 Roues (exigé par les assurances vol vélo/VAE), support cadre inclus.",
            "description": "Meilleur rapport sécurité/prix pour sécuriser un vélo ou VAE en ville. Anse 24 cm permettant d'attacher cadre + roue avant à un arceau fixe.",
            "key_specs": {
                "homologation": "ART2 / FUB 2 Roues",
                "niveau_securite": "8/10",
                "poids": "1.39 kg"
            },
            "tags": ["ART2", "FUB 2 Roues", "Assurance VAE", "8/10"],
            "specs": [
                {
                    "group": "Sécurité & Dimensions",
                    "items": [
                        {"label": "Homologations", "value": "ART2, Sold Secure Silver, FUB 2 Roues"},
                        {"label": "Dimensions utiles", "value": "24 x 10,8 cm (anse Ø 13 mm)"},
                        {"label": "Clés", "value": "3 clés fournies (reproductibles avec numéro)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1874101", "size": "L (24 cm)", "color": "Noir", "ean": "3608439331481", "price": 39.99, "weight": "1.39 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8605298", "relation": "Antivol recommandé assurance"},
                {"target_model_code": "8605830", "relation": "Antivol recommandé assurance"}
            ]
        },
        {
            "model_code": "8735625",
            "name": "Antivol Chaîne Vélo 900 L ART2 (110 cm)",
            "brand": "ELOPS",
            "category": "Accessoires",
            "subcategory": "Antivols",
            "price": 49.99,
            "is_new": True,
            "status": "active",
            "rating": 4.7,
            "review_count": 320,
            "summary": "Chaîne maillons carrés 8 mm en acier cémenté, longueur 110 cm idéale pour vélos cargos / VAE et poteaux larges, homologuée ART2.",
            "description": "Gaine textile anti-rayures, longueur généreuse permettant d'attacher facilement un vélo cargo Longtail ou deux vélos ensemble.",
            "key_specs": {
                "homologation": "ART2",
                "niveau_securite": "8/10",
                "longueur": "110 cm"
            },
            "tags": ["ART2", "110 cm", "Cargo", "8/10"],
            "specs": [
                {
                    "group": "Caractéristiques",
                    "items": [
                        {"label": "Longueur", "value": "110 cm (maillons carrés 8 mm)"},
                        {"label": "Homologation", "value": "ART2 / FUB 2 Roues"},
                        {"label": "Poids", "value": "2,1 kg"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4535625", "size": "110 cm (L)", "color": "Noir", "ean": "3608439735625", "price": 49.99, "weight": "2.1 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8605830", "relation": "Antivol chaîne Cargo"}
            ]
        },
        {
            "model_code": "8584245",
            "name": "Éclairage Vélo LED Avant FL 920 USB (600 Lumens)",
            "brand": "ELOPS",
            "category": "Accessoires",
            "subcategory": "Éclairage",
            "price": 39.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 410,
            "summary": "Feu avant puissant 600 lumens rechargeable USB-C pour voir et être vu de nuit sur routes non éclairées et chemins.",
            "description": "Faisceau large homogène, 3 modes (600 lm / 300 lm / flash), boîtier aluminium étanche IPX4 et indicateur batterie.",
            "key_specs": {
                "puissance": "600 Lumens",
                "recharge": "USB-C",
                "etancheite": "IPX4"
            },
            "tags": ["600 lm", "USB-C", "Voir la nuit", "Alu IPX4"],
            "specs": [
                {
                    "group": "Autonomie & Modes",
                    "items": [
                        {"label": "Mode Power (600 lm)", "value": "2h00"},
                        {"label": "Mode Eco (300 lm)", "value": "4h30"},
                        {"label": "Mode Flash", "value": "12h00"},
                        {"label": "Fixation", "value": "Cintre Ø 22 à 35 mm sans outil"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4214245", "size": "Unique", "color": "Noir", "ean": "3608439584245", "price": 39.99, "weight": "145 g"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8303706",
            "name": "Pompe à Pied Vélo 900 Double Embout Manomètre (10 Bars)",
            "brand": "BTWIN",
            "category": "Accessoires",
            "subcategory": "Gonflage",
            "price": 34.99,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 3100,
            "summary": "Pompe à pied corps aluminium jusqu'à 10 bars (145 PSI), tête double embout Presta/Schrader sans démontage et manomètre lisible.",
            "description": "Indispensable pour gonfler avec précision aussi bien les pneus route haute pression (7-8 bars) que les VTT et VTC.",
            "key_specs": {
                "pression_max": "10 bars / 145 PSI",
                "valves": "Presta / Schrader / Dunlop"
            },
            "tags": ["10 bars", "Presta & Schrader", "Manomètre", "Alu"],
            "specs": [
                {
                    "group": "Caractéristiques",
                    "items": [
                        {"label": "Pression max", "value": "10 bars / 145 PSI"},
                        {"label": "Embout", "value": "Double tête verrouillable Presta + Schrader"},
                        {"label": "Pièces SAV", "value": "Flexible + embout disponibles en pièce détachée atelier"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1743706", "size": "Unique", "color": "Noir / Alu", "ean": "3608439303706", "price": 34.99, "weight": "1.2 kg"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8364376",
            "name": "Porte-Bagages Vélo 500 Compatible Disques (27 kg) 26\"-28\"",
            "brand": "ELOPS",
            "category": "Accessoires",
            "subcategory": "Bagagerie & Transport",
            "price": 34.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 1480,
            "summary": "Porte-bagages aluminium compatible freins à disques et patins, charge max 27 kg (homologué siège bébé), fixation OneSecondClip.",
            "description": "Se monte sur les cadres équipés d'œillets arrière (Riverside, Triban, Rockrider ST/EXPL avec adaptateur). Compatible sacoches et paniers Elops.",
            "key_specs": {
                "charge_max": "27 kg",
                "compatibilite_frein": "Disques & Patins"
            },
            "tags": ["27 kg", "Siège bébé OK", "Disques OK", "OneSecondClip"],
            "specs": [
                {
                    "group": "Montage",
                    "items": [
                        {"label": "Tailles de roues", "value": "26\", 27,5\", 28\" / 700c"},
                        {"label": "Visserie fournie", "value": "Vis M5 + pattes réglables"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2086437", "size": "26\"-28\" Universel", "color": "Noir", "ean": "3608439364376", "price": 34.99, "weight": "1.1 kg"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8577925", "relation": "Porte-bagages compatible"}
            ]
        },
        {
            "model_code": "8549428",
            "name": "Compteur Vélo GPS BC900 ANT+ / Bluetooth",
            "brand": "VAN RYSEL",
            "category": "Accessoires",
            "subcategory": "Électronique & GPS",
            "price": 119.99,
            "previous_price": 129.99,
            "price_delta": -10.0,
            "is_new": False,
            "status": "active",
            "rating": 4.5,
            "review_count": 620,
            "summary": "Compteur GPS vélo 15 h d'autonomie, compatible capteurs ANT+/BLE (cardio, cadence, puissance), synchro auto Strava via Decathlon Connect.",
            "description": "Écran haute visibilité personnalisable jusqu'à 5 données par page, guidage trace GPX fil d'Ariane et support déporté inclus.",
            "key_specs": {
                "autonomie": "15 h",
                "capteurs": "ANT+ & Bluetooth",
                "etancheite": "IPX7"
            },
            "tags": ["GPS", "ANT+", "Strava", "GPX", "Support déporté"],
            "specs": [
                {
                    "group": "Fonctions",
                    "items": [
                        {"label": "Navigation", "value": "Suivi de trace GPX"},
                        {"label": "Connectivité", "value": "ANT+, Bluetooth Smart, synchro Strava / Decathlon Connect"},
                        {"label": "Fixation", "value": "Quart de tour compatible Garmin"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4109428", "size": "Unique", "color": "Noir", "ean": "3608439549428", "price": 119.99, "weight": "46 g"}
            ],
            "auto_compatibles": []
        },

        # =====================================================================
        # 4. ÉQUIPEMENT & TEXTILE (Casques, Cuissards, Gants, Chaussures)
        # =====================================================================
        {
            "model_code": "8500016",
            "name": "Casque Vélo Route ROADR 500 Blanc",
            "brand": "VAN RYSEL",
            "category": "Équipement & Textile",
            "subcategory": "Casques",
            "price": 49.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 1890,
            "summary": "Casque route ventilé et léger (275 g en M), serrage occipital 360° à molette, emplacement lunettes, norme EN 1078.",
            "description": "Inspiré des casques pro Aerofit : compact, bien aéré et compatible avec une queue de cheval.",
            "key_specs": {
                "norme": "EN 1078",
                "poids": "275 g (M)"
            },
            "tags": ["Route", "275 g", "EN 1078", "Ventilé"],
            "specs": [
                {
                    "group": "Tailles & Sécurité",
                    "items": [
                        {"label": "Tour de tête M", "value": "55 à 59 cm"},
                        {"label": "Tour de tête L", "value": "59 à 62 cm"},
                        {"label": "Norme", "value": "EN 1078 (mousse EPS In-Mold)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2540011", "size": "M (55-59 cm)", "color": "Blanc", "ean": "3608439500011", "price": 49.99, "weight": "275 g"},
                {"article_code": "2540012", "size": "L (59-62 cm)", "color": "Blanc", "ean": "3608439500012", "price": 49.99, "weight": "330 g"},
                {"article_code": "2540013", "size": "M (55-59 cm)", "color": "Noir", "ean": "3608439500013", "price": 49.99, "weight": "275 g"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8641616",
            "name": "Casque VTT EXPL 500 Couvrant Visière Fixe Noir",
            "brand": "ROCKRIDER",
            "category": "Équipement & Textile",
            "subcategory": "Casques",
            "price": 34.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 920,
            "summary": "Casque VTT couvrant la nuque, 17 aérations, mousse lavable, visière pare-branches et molette de serrage ergonomique.",
            "description": "Protection étendue sur l'arrière du crâne et les tempes pour la randonnée VTT engagée.",
            "key_specs": {
                "norme": "EN 1078",
                "poids": "320 g (M)"
            },
            "tags": ["VTT", "Couvrant nuque", "Visière", "EN 1078"],
            "specs": [
                {
                    "group": "Tailles",
                    "items": [
                        {"label": "S", "value": "52-55 cm"},
                        {"label": "M", "value": "55-59 cm"},
                        {"label": "L", "value": "59-62 cm"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4381601", "size": "S (52-55 cm)", "color": "Noir Mat", "ean": "3608439641601", "price": 34.99, "weight": "295 g"},
                {"article_code": "4381602", "size": "M (55-59 cm)", "color": "Noir Mat", "ean": "3608439641602", "price": 34.99, "weight": "320 g"},
                {"article_code": "4381603", "size": "L (59-62 cm)", "color": "Noir Mat", "ean": "3608439641603", "price": 34.99, "weight": "350 g"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8548341",
            "name": "Cuissard Vélo Court à Bretelles RC500 Peau Gel",
            "brand": "VAN RYSEL",
            "category": "Équipement & Textile",
            "subcategory": "Textile",
            "price": 49.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 1410,
            "summary": "Cuissard confort sorties 3h+ avec peau ergonomique mousse haute densité + inserts gel et bretelles mesh respirantes.",
            "description": "Maintien cuisse sans compression excessive grâce aux larges bandes siliconées.",
            "key_specs": {
                "duree_sortie": "3h et +",
                "peau": "Mousse + Gel"
            },
            "tags": ["Peau Gel", "Bretelles", "Sorties 3h+"],
            "specs": [
                {
                    "group": "Conception",
                    "items": [
                        {"label": "Peau", "value": "Mousse 100 kg/m³ + insert gel ischions"},
                        {"label": "Entretien", "value": "Lavage 30°C sans adoucissant"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4098341", "size": "S", "color": "Noir", "ean": "3608439548341", "price": 49.99},
                {"article_code": "4098342", "size": "M", "color": "Noir", "ean": "3608439548342", "price": 49.99},
                {"article_code": "4098343", "size": "L", "color": "Noir", "ean": "3608439548343", "price": 49.99},
                {"article_code": "4098344", "size": "XL", "color": "Noir", "ean": "3608439548344", "price": 49.99}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8641512",
            "name": "Chaussures VTT Automatiques RACE 700 SPD Serrage Molette",
            "brand": "ROCKRIDER",
            "category": "Équipement & Textile",
            "subcategory": "Chaussures",
            "price": 89.99,
            "is_new": True,
            "status": "active",
            "rating": 4.7,
            "review_count": 175,
            "summary": "Chaussures VTT / Gravel rigides semelle nylon/fibre de verre, serrage micrométrique double molette et compatibilité cales SPD 2 trous.",
            "description": "Bon transfert de puissance en XC et Gravel, crampons TPU adhérents pour les passages à pied.",
            "key_specs": {
                "cales": "SPD 2 trous",
                "serrage": "Double molette"
            },
            "tags": ["SPD 2 trous", "VTT & Gravel", "Double molette"],
            "specs": [
                {
                    "group": "Compatibilité",
                    "items": [
                        {"label": "Pédales", "value": "Toutes pédales automatiques 2 trous (Shimano SPD, Crankbrothers, Time)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4381541", "size": "41", "color": "Noir", "ean": "3608439641541", "price": 89.99},
                {"article_code": "4381542", "size": "42", "color": "Noir", "ean": "3608439641542", "price": 89.99},
                {"article_code": "4381543", "size": "43", "color": "Noir", "ean": "3608439641543", "price": 89.99},
                {"article_code": "4381544", "size": "44", "color": "Noir", "ean": "3608439641544", "price": 89.99}
            ],
            "auto_compatibles": []
        },

        # =====================================================================
        # 5. OUTILLAGE & ENTRETIEN (Pied d'atelier, Clés, Lubrifiant, Testeur)
        # =====================================================================
        {
            "model_code": "8550487",
            "name": "Pied d'Atelier Vélo 500 Charge Max 25 kg (Compatible VAE)",
            "brand": "BTWIN",
            "category": "Outillage & Entretien",
            "subcategory": "Atelier",
            "price": 79.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 1540,
            "summary": "Pied d'atelier pliable très stable (trépied), pince rotative 360° (Ø 25-55 mm), plateau porte-outils magnétique, charge max 25 kg.",
            "description": "Idéal à la maison pour régler la transmission, purger les freins ou nettoyer la transmission à hauteur d'homme.",
            "key_specs": {
                "charge_max": "25 kg",
                "hauteur": "110 à 152 cm"
            },
            "tags": ["25 kg", "VAE OK", "Rotatif 360°", "Pliable"],
            "specs": [
                {
                    "group": "Caractéristiques Atelier",
                    "items": [
                        {"label": "Capacité", "value": "Jusqu'à 25 kg (serrer de préférence sur la tige de selle alu)"},
                        {"label": "Diamètre mâchoire", "value": "25 à 55 mm avec protection caoutchouc"},
                        {"label": "Hauteur réglable", "value": "1,10 m à 1,52 m"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4150487", "size": "Unique", "color": "Noir", "ean": "3608439550487", "price": 79.99, "weight": "7.2 kg"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8758612",
            "name": "Clé Dynamométrique Vélo 4 à 24 Nm + Embouts Hex & Torx",
            "brand": "BTWIN",
            "category": "Outillage & Entretien",
            "subcategory": "Outillage",
            "price": 49.99,
            "is_new": True,
            "status": "active",
            "rating": 4.8,
            "review_count": 215,
            "summary": "Clé dynamométrique 1/4\" réglable de 4 à 24 Nm (précision ±4%), livrée en coffret avec douilles Allen 3/4/5/6/8/10 mm et Torx T20/T25/T30.",
            "description": "Indispensable pour serrer au couple les cadres/cintres carbone, potences (5-6 Nm), vis de disques T25 (6 Nm) et manivelles (12-14 Nm).",
            "key_specs": {
                "plage_couple": "4 - 24 Nm",
                "embouts": "H3 à H10 + T20/T25/T30"
            },
            "tags": ["4-24 Nm", "Carbone indispensable", "Torx T25", "Coffret"],
            "specs": [
                {
                    "group": "Contenu & Usage",
                    "items": [
                        {"label": "Plage de couple", "value": "4 à 24 Nm par pas de 0,2 Nm"},
                        {"label": "Embouts inclus", "value": "Hex 3, 4, 5, 6, 8, 10 mm + H5 long + Torx T20, T25, T30"},
                        {"label": "Conseil conservation", "value": "Toujours remettre à la valeur mini (4 Nm) après usage pour préserver le ressort"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4578612", "size": "4 - 24 Nm", "color": "Noir / Argent", "ean": "3608439758612", "price": 49.99, "weight": "780 g"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8351086",
            "name": "Testeur d'Usure de Chaîne Vélo (0,5 % / 0,75 % / 1 %)",
            "brand": "BTWIN",
            "category": "Outillage & Entretien",
            "subcategory": "Outillage",
            "price": 5.99,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 870,
            "summary": "Jauge métal instantanée pour vérifier l'allongement de chaîne (1 à 12 vitesses) et sauver sa cassette avant usure irréversible.",
            "description": "Repères 0,5% (remplacement 11/12v), 0,75% (remplacement 8/9/10v) et 1% (cassette probablement à remplacer aussi).",
            "key_specs": {
                "seuils": "0.5% / 0.75% / 1.0%",
                "compatibilite": "1 à 12 vitesses"
            },
            "tags": ["Diagnostic atelier", "0.5% / 0.75%", "1-12v"],
            "specs": [
                {
                    "group": "Grille Diagnostic Atelier",
                    "items": [
                        {"label": "0,5 % passe", "value": "Changer la chaîne en 11v et 12v"},
                        {"label": "0,75 % passe", "value": "Changer la chaîne en 7/8/9/10v"},
                        {"label": "1,0 % passe", "value": "Prévoir chaîne + cassette (et vérifier les plateaux)"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "2049186", "size": "Unique", "color": "Acier", "ean": "3608439351086", "price": 5.99, "weight": "35 g"}
            ],
            "auto_compatibles": [
                {"target_model_code": "8542610", "relation": "Contrôle chaîne 10v"},
                {"target_model_code": "8542611", "relation": "Contrôle chaîne 11v"},
                {"target_model_code": "8652112", "relation": "Contrôle chaîne 12v"}
            ]
        },
        {
            "model_code": "8299115",
            "name": "Lubrifiant Chaîne Vélo Tout Temps PTFE (100 ml)",
            "brand": "BTWIN",
            "category": "Outillage & Entretien",
            "subcategory": "Entretien",
            "price": 6.99,
            "is_new": False,
            "status": "active",
            "rating": 4.7,
            "review_count": 2340,
            "summary": "Huile lubrifiante polyvalente PTFE pour conditions sèches et humides, protège de la corrosion et réduit les frottements.",
            "description": "Appliquer une goutte par rouleau sur chaîne propre et sèche, laisser pénétrer 2 min puis essuyer le surplus au chiffon.",
            "key_specs": {
                "volume": "100 ml",
                "conditions": "Tout temps (Sec & Humide)"
            },
            "tags": ["PTFE", "Tout temps", "100 ml", "Entretien"],
            "specs": [
                {
                    "group": "Usage",
                    "items": [
                        {"label": "Contenance", "value": "100 ml"},
                        {"label": "Précaution", "value": "Ne jamais projeter près des disques ou plaquettes de frein"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1729115", "size": "100 ml", "color": "Flacon compte-gouttes", "ean": "3608439299115", "price": 6.99, "weight": "115 g"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8586974",
            "name": "Dégraissant Transmission Vélo Végétal Biodégradable (500 ml)",
            "brand": "BTWIN",
            "category": "Outillage & Entretien",
            "subcategory": "Entretien",
            "price": 9.99,
            "is_new": False,
            "status": "active",
            "rating": 4.6,
            "review_count": 1120,
            "summary": "Dégraissant végétal puissant sans solvant agressif pour chaîne, cassette, dérailleur et plateaux.",
            "description": "Dissout rapidement les graisses noires et boues. Rincer à l'eau claire puis relubrifier immédiatement après séchage.",
            "key_specs": {
                "volume": "500 ml",
                "formule": "Végétale biodégradable"
            },
            "tags": ["Végétal", "500 ml", "Chaîne & Cassette"],
            "specs": [
                {
                    "group": "Application",
                    "items": [
                        {"label": "Format", "value": "Vaporisateur 500 ml"},
                        {"label": "Temps d'action", "value": "2 à 5 minutes avant brossage et rinçage"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "4226974", "size": "500 ml", "color": "Spray", "ean": "3608439586974", "price": 9.99, "weight": "540 g"}
            ],
            "auto_compatibles": []
        },
        {
            "model_code": "8047839",
            "name": "Lot de 3 Démonte-Pneus Renforcés Polyamide",
            "brand": "BTWIN",
            "category": "Outillage & Entretien",
            "subcategory": "Outillage",
            "price": 2.99,
            "is_new": False,
            "status": "active",
            "rating": 4.8,
            "review_count": 4890,
            "summary": "Les 3 démonte-pneus jaunes cultes : incassables, clipsables entre eux, crochet rayon intégré, n'abîment pas les jantes alu ou carbone.",
            "description": "Indispensables en sortie et en atelier même sur pneus rigides type Marathon Plus.",
            "key_specs": {
                "quantite": "Lot de 3",
                "materiau": "Polyamide PA66 renforcé"
            },
            "tags": ["Lot de 3", "Polyamide", "Anti-rayure jante"],
            "specs": [
                {
                    "group": "Caractéristiques",
                    "items": [
                        {"label": "Matière", "value": "PA66 haute résistance"},
                        {"label": "Ergonomie", "value": "Crochet de maintien sur rayon + empilage clipsé"}
                    ]
                }
            ],
            "variants": [
                {"article_code": "1167839", "size": "Lot de 3", "color": "Jaune", "ean": "3608439047839", "price": 2.99, "weight": "42 g"}
            ],
            "auto_compatibles": []
        }
    ]


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    out = root / "data" / "demo_cycle_catalog.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    products = build_demo_products()
    out.write_text(
        json.dumps({"products": products}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[D4-ML] Demo catalog generated: {len(products)} products -> {out}")


if __name__ == "__main__":
    main()
