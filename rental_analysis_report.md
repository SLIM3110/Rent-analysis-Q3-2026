# Dubai Rental Transactions Analysis

**Data file:** rents-2026-03-10.csv  
**Total transactions:** 94,482  
**New contracts:** 45,504 (48.2%)  
**Renewals:** 48,978 (51.8%)  
**Average annual rent:** 438,630 AED  
**Median annual rent:** 80,000 AED

---

## 1. Top Areas by Transaction Volume (New vs Renewal)

| AREA_EN                           |   New |   Renewed |   Total |   New_Pct |   Renewed_Pct |
|:----------------------------------|------:|----------:|--------:|----------:|--------------:|
| Al Warsan First                   |  3095 |      4410 |    7505 |      41.2 |          58.8 |
| Jabal Ali First                   |  2127 |      4704 |    6831 |      31.1 |          68.9 |
| Al Barsha South Fourth            |  4241 |      2476 |    6717 |      63.1 |          36.9 |
| Burj Khalifa                      |  2520 |      1795 |    4315 |      58.4 |          41.6 |
| Al Khairan First                  |  2493 |      1696 |    4189 |      59.5 |          40.5 |
| Business Bay                      |  2530 |      1587 |    4117 |      61.5 |          38.5 |
| Marsa Dubai                       |  1895 |      1819 |    3714 |      51   |          49   |
| Nadd Hessa                        |  1233 |      2342 |    3575 |      34.5 |          65.5 |
| Dubai Investment Park Second      |  1225 |      2114 |    3339 |      36.7 |          63.3 |
| Jabal Ali Industrial First        |  2193 |      1038 |    3231 |      67.9 |          32.1 |
| Me'Aisem First                    |  1396 |      1212 |    2608 |      53.5 |          46.5 |
| Al Barshaa South Third            |  1330 |      1046 |    2376 |      56   |          44   |
| Warsan Fourth                     |   997 |      1349 |    2346 |      42.5 |          57.5 |
| Wadi Al Safa 5                    |   961 |      1374 |    2335 |      41.2 |          58.8 |
| Al Hebiah Fifth                   |  1137 |      1132 |    2269 |      50.1 |          49.9 |
| Al Merkadh                        |  1456 |       653 |    2109 |      69   |          31   |
| Madinat Al Mataar                 |  1104 |      1002 |    2106 |      52.4 |          47.6 |
| Al Hebiah Fourth                  |  1025 |      1063 |    2088 |      49.1 |          50.9 |
| Al Thanyah Fifth                  |   967 |      1012 |    1979 |      48.9 |          51.1 |
| Dubai Investment Park First       |   576 |      1386 |    1962 |      29.4 |          70.6 |
| Al Goze Industrial Second         |   200 |      1570 |    1770 |      11.3 |          88.7 |
| Al Thanyah First                  |   586 |       871 |    1457 |      40.2 |          59.8 |
| Wadi Al Safa 2                    |   692 |       754 |    1446 |      47.9 |          52.1 |
| Hadaeq Sheikh Mohammed Bin Rashid |   774 |       547 |    1321 |      58.6 |          41.4 |
| Wadi Al Safa 3                    |   456 |       809 |    1265 |      36   |          64   |
| Al Yelayiss 2                     |   569 |       601 |    1170 |      48.6 |          51.4 |
| Mirdif                            |   183 |       966 |    1149 |      15.9 |          84.1 |
| Al Hebiah Third                   |   614 |       417 |    1031 |      59.6 |          40.4 |
| Madinat Hind 4                    |   572 |       420 |     992 |      57.7 |          42.3 |
| Palm Jumeirah                     |   552 |       394 |     946 |      58.4 |          41.6 |

---

## 2. Top Areas by Rental Value Bands (AED)

| AREA_EN                           |   0-30K |   30-50K |   50-70K |   70-90K |   90-120K |   120-150K |   150-200K |   200K+ |   Total |
|:----------------------------------|--------:|---------:|---------:|---------:|----------:|-----------:|-----------:|--------:|--------:|
| Al Warsan First                   |    2154 |     4146 |      693 |      108 |       183 |         31 |          6 |     184 |    7505 |
| Jabal Ali First                   |     168 |     2018 |     1918 |     1300 |       478 |        170 |        147 |     632 |    6831 |
| Al Barsha South Fourth            |      34 |      931 |     2260 |     1924 |       822 |        277 |        182 |     287 |    6717 |
| Burj Khalifa                      |      15 |       15 |       46 |       93 |       575 |        862 |        937 |    1772 |    4315 |
| Al Khairan First                  |       2 |        0 |       17 |      452 |      1433 |        951 |        921 |     413 |    4189 |
| Business Bay                      |      13 |       67 |      446 |     1122 |      1064 |        652 |        522 |     231 |    4117 |
| Marsa Dubai                       |      10 |       37 |      221 |      607 |       818 |        719 |        617 |     685 |    3714 |
| Nadd Hessa                        |      34 |     1351 |     1280 |      461 |       149 |         37 |        127 |     136 |    3575 |
| Dubai Investment Park Second      |     220 |      365 |      175 |       64 |        50 |         30 |         73 |    2362 |    3339 |
| Jabal Ali Industrial First        |     142 |       80 |       37 |       35 |        46 |         56 |         63 |    2772 |    3231 |
| Me'Aisem First                    |      80 |      776 |      633 |      422 |       275 |        154 |         67 |     201 |    2608 |
| Al Barshaa South Third            |      31 |      550 |      916 |      531 |       233 |         86 |         19 |      10 |    2376 |
| Warsan Fourth                     |     126 |     1323 |      784 |      101 |         9 |          2 |          1 |       0 |    2346 |
| Wadi Al Safa 5                    |      40 |      744 |      647 |      148 |        32 |        139 |        384 |     201 |    2335 |
| Al Hebiah Fifth                   |      24 |      500 |      740 |      392 |       130 |         59 |         48 |     376 |    2269 |
| Al Merkadh                        |       3 |      231 |      552 |      483 |       444 |        160 |        143 |      93 |    2109 |
| Madinat Al Mataar                 |      28 |      584 |      443 |      291 |       362 |        153 |        110 |     135 |    2106 |
| Al Hebiah Fourth                  |      23 |      864 |      567 |      235 |        68 |         16 |         62 |     253 |    2088 |
| Al Thanyah Fifth                  |      15 |       43 |      356 |      460 |       440 |        206 |        175 |     284 |    1979 |
| Dubai Investment Park First       |      55 |      302 |      290 |      216 |        93 |         62 |         61 |     883 |    1962 |
| Al Goze Industrial Second         |      26 |      571 |      875 |       11 |        22 |          0 |         13 |     252 |    1770 |
| Al Thanyah First                  |       4 |       46 |      477 |      462 |       214 |        111 |         73 |      70 |    1457 |
| Wadi Al Safa 2                    |      17 |      584 |      505 |      169 |       103 |          7 |         12 |      49 |    1446 |
| Hadaeq Sheikh Mohammed Bin Rashid |       2 |       14 |      107 |      176 |       298 |        129 |        186 |     409 |    1321 |
| Wadi Al Safa 3                    |       6 |      315 |      311 |      192 |        52 |         22 |         62 |     305 |    1265 |

---

## 3. Most In-Demand Buildings / Projects (Overall)

|                                                              |   New |   Renewed |   Total |
|:-------------------------------------------------------------|------:|----------:|--------:|
| ('Al Hebiah Fifth', 'REMRAAM')                               |   536 |       566 |    1102 |
| ('Al Hebiah Fifth', 'REMRAAM - AL RAMTH 2')                  |   268 |       283 |     551 |
| ('Al Hebiah Fifth', 'Remraam - Al Ramth')                    |   268 |       283 |     551 |
| ('Al Warsan First', 'INTERNATIONAL CITY EMARATI')            |   187 |       249 |     436 |
| ('Al Hebiah Second', 'Azizi Mirage 1')                       |   316 |         0 |     316 |
| ('Wadi Al Safa 5', 'SKY COURTS')                             |   132 |       178 |     310 |
| ("Me'Aisem First", 'LAKESIDE')                               |   123 |       180 |     303 |
| ('Al Khairan First', 'Creek Beach - Savanna-Cedar-Mangrove') |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Orchid')                 |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Canopy - Moor')          |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Rosewater')              |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Grove')                  |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Lotus')                  |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Bayshore')               |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Breeze')                 |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - VIDA Residences')        |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Surf')                   |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Summer')                 |   170 |       115 |     285 |
| ('Al Khairan First', 'Creek Beach - Sunset')                 |   170 |       115 |     285 |
| ('Dubai Investment Park Second', 'RITAJ')                    |    89 |       182 |     271 |
| ('Burj Khalifa', 'ACT ONE | ACT TWO')                        |   148 |        84 |     232 |
| ('Burj Khalifa', 'BURJ PARK V')                              |   148 |        84 |     232 |
| ('Burj Khalifa', 'Il PRIMO')                                 |   148 |        84 |     232 |
| ('Burj Khalifa', 'THE ADDRESS DUBAI OPERA')                  |   148 |        84 |     232 |
| ('Burj Khalifa', 'Opera Grand')                              |   148 |        84 |     232 |
| ('Burj Khalifa', 'BURJ PARK III')                            |   148 |        84 |     232 |
| ('Burj Khalifa', 'The St. Regis Residences, Downtown Dubai') |   148 |        84 |     232 |
| ('Burj Khalifa', 'THE MANSION')                              |   148 |        84 |     232 |
| ('Burj Khalifa', 'Grande')                                   |   148 |        84 |     232 |
| ('Burj Khalifa', 'M BURJ')                                   |   148 |        84 |     232 |

---

## 4. Transactions Above 90,000 AED — Deep Dive

**Transactions above 90K AED:** 40,481 (42.8% of total)  
**Average rent (>90K):** 948,217 AED  
**Median rent (>90K):** 170,000 AED

### 4a. Top Areas Above 90K (New vs Renewal)

| AREA_EN                           |   New |   Renewed |   Total |
|:----------------------------------|------:|----------:|--------:|
| Burj Khalifa                      |  2430 |      1716 |    4146 |
| Al Khairan First                  |  2389 |      1329 |    3718 |
| Jabal Ali Industrial First        |  2016 |       921 |    2937 |
| Marsa Dubai                       |  1508 |      1331 |    2839 |
| Dubai Investment Park Second      |   929 |      1586 |    2515 |
| Business Bay                      |  1578 |       891 |    2469 |
| Al Barsha South Fourth            |  1213 |       355 |    1568 |
| Jabal Ali First                   |   553 |       874 |    1427 |
| Al Thanyah Fifth                  |   556 |       549 |    1105 |
| Dubai Investment Park First       |   277 |       822 |    1099 |
| Hadaeq Sheikh Mohammed Bin Rashid |   627 |       395 |    1022 |
| Palm Jumeirah                     |   511 |       380 |     891 |
| Al Merkadh                        |   598 |       242 |     840 |
| Madinat Al Mataar                 |   482 |       278 |     760 |
| Wadi Al Safa 5                    |   449 |       307 |     756 |
| Me'Aisem First                    |   468 |       229 |     697 |
| Al Hebiah Fifth                   |   521 |        92 |     613 |
| Al Thanyah Third                  |   250 |       338 |     588 |
| Al Yelayiss 2                     |   270 |       262 |     532 |
| Madinat Hind 4                    |   330 |       182 |     512 |
| Al Thanayah Fourth                |   195 |       286 |     481 |
| Al Thanyah First                  |   279 |       189 |     468 |
| Nadd Hessa                        |   149 |       300 |     449 |
| Al Warsan Second                  |   188 |       259 |     447 |
| Wadi Al Safa 3                    |   145 |       296 |     441 |
| Al Warsan First                   |   259 |       145 |     404 |
| Al Hebiah Fourth                  |   262 |       137 |     399 |
| Wadi Al Safa 7                    |   161 |       236 |     397 |
| Saih Shuaib 3                     |   203 |       157 |     360 |
| Al Barshaa South Third            |   236 |       112 |     348 |

### 4b. Top Areas Above 90K — Avg & Median Rent

| AREA_EN                           |   Avg_Rent |   Median_Rent |   Transactions |
|:----------------------------------|-----------:|--------------:|---------------:|
| Burj Khalifa                      |     254332 |        185000 |           4146 |
| Al Khairan First                  |     148303 |        135000 |           3718 |
| Jabal Ali Industrial First        |    4587504 |       2145480 |           2937 |
| Marsa Dubai                       |     194683 |        146108 |           2839 |
| Dubai Investment Park Second      |    2562149 |       1950000 |           2515 |
| Business Bay                      |     171346 |        130000 |           2469 |
| Al Barsha South Fourth            |    1094649 |        120000 |           1568 |
| Jabal Ali First                   |     713797 |        170000 |           1427 |
| Al Thanyah Fifth                  |     201249 |        135000 |           1105 |
| Dubai Investment Park First       |     683291 |        446400 |           1099 |
| Hadaeq Sheikh Mohammed Bin Rashid |     242508 |        175000 |           1022 |
| Palm Jumeirah                     |     500223 |        247538 |            891 |
| Al Merkadh                        |     190998 |        120000 |            840 |
| Madinat Al Mataar                 |     575185 |        125000 |            760 |
| Wadi Al Safa 5                    |     215501 |        172000 |            756 |
| Me'Aisem First                    |     364187 |        135000 |            697 |
| Al Hebiah Fifth                   |    2327176 |       3791261 |            613 |
| Al Thanyah Third                  |     167923 |        150000 |            588 |
| Al Yelayiss 2                     |     140930 |        144000 |            532 |
| Madinat Hind 4                    |     175207 |        110000 |            512 |
| Al Thanayah Fourth                |     372181 |        210000 |            481 |
| Al Thanyah First                  |     196551 |        125000 |            468 |
| Nadd Hessa                        |     355919 |        159390 |            449 |
| Al Warsan Second                  |    2880245 |       3300000 |            447 |
| Wadi Al Safa 3                    |    9033307 |      16275000 |            441 |
| Al Warsan First                   |     789266 |        130000 |            404 |
| Al Hebiah Fourth                  |     271915 |        225000 |            399 |
| Wadi Al Safa 7                    |     201138 |        160000 |            397 |
| Saih Shuaib 3                     |    1184989 |       1425276 |            360 |
| Al Barshaa South Third            |     131571 |        110000 |            348 |

### 4c. Most In-Demand Buildings / Projects Above 90K AED

|                                                              |   Transactions |   Avg_Rent |   Median_Rent |   New |   Renewed |
|:-------------------------------------------------------------|---------------:|-----------:|--------------:|------:|----------:|
| ('Al Hebiah Fifth', 'REMRAAM')                               |            274 |    2582768 |       3791261 |   228 |        46 |
| ('Al Khairan First', 'Creek Beach - Sunset')                 |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - VIDA Residences')        |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Orchid')                 |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Canopy - Moor')          |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Grove')                  |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Lotus')                  |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Bayshore')               |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Rosewater')              |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Savanna-Cedar-Mangrove') |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Surf')                   |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Summer')                 |            249 |     144052 |        130000 |   162 |        87 |
| ('Al Khairan First', 'Creek Beach - Breeze')                 |            249 |     144052 |        130000 |   162 |        87 |
| ('Burj Khalifa', 'The St. Regis Residences, Downtown Dubai') |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'THE MANSION')                              |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'THE ADDRESS DUBAI OPERA')                  |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'ACT ONE | ACT TWO')                        |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'BURJ PARK V')                              |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'BURJ PARK III')                            |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'M BURJ')                                   |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'Il PRIMO')                                 |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'Grande')                                   |            230 |     296653 |        220000 |   147 |        83 |
| ('Burj Khalifa', 'Opera Grand')                              |            230 |     296653 |        220000 |   147 |        83 |
| ('Business Bay', 'AL HABTOOR CITY')                          |            145 |     229023 |        150000 |    76 |        69 |
| ('Business Bay', 'Al Habtoor Tower')                         |            145 |     229023 |        150000 |    76 |        69 |
| ('Palm Jumeirah', 'DUSIT EMIRATES SARAY')                    |            141 |    1046417 |        710732 |   138 |         3 |
| ('Zaabeel Second', 'Downtown Views II')                      |            139 |     177715 |        170000 |    69 |        70 |
| ('Al Hebiah Fifth', 'REMRAAM - AL RAMTH 2')                  |            137 |    2582768 |       3791261 |   114 |        23 |
| ('Al Hebiah Fifth', 'Remraam - Al Ramth')                    |            137 |    2582768 |       3791261 |   114 |        23 |
| ('Al Merkadh', 'Sobha Hartland - The Crest')                 |            116 |     149046 |        147500 |   116 |         0 |
| ('Al Hebiah Fourth', 'Elan')                                 |            102 |     207323 |        200270 |    48 |        54 |
| ('Hadaeq Sheikh Mohammed Bin Rashid', 'PARK RIDGE')          |             94 |     140412 |        120000 |    50 |        44 |
| ('Al Khairan First', 'THE DUBAI CREEK RESIDENCES')           |             88 |     203193 |        200000 |    47 |        41 |
| ('Al Khairan First', 'HARBOUR VIEWS')                        |             84 |     164021 |        149281 |    46 |        38 |
| ('Business Bay', 'DAMAC TOWERS BY PARAMOUNT')                |             81 |     144962 |        135000 |    57 |        24 |
| ('Business Bay', 'LA RESIDENCE 3 AT THE LOTUS')              |             81 |     144962 |        135000 |    57 |        24 |
| ('Business Bay', 'LA RESIDENCE 4 AT THE LOTUS')              |             81 |     144962 |        135000 |    57 |        24 |
| ('Burj Khalifa', 'FORTE')                                    |             81 |     214262 |        190000 |    49 |        32 |
| ('Palm Jumeirah', 'MARINA RESIDENCE')                        |             79 |     269611 |        215000 |    34 |        45 |
| ('Al Yelayiss 2', 'NOOR TOWNHOUSES')                         |             78 |     149206 |        149642 |    28 |        50 |

---

## 5. Highest-Attention Areas (Above 90K AED) — Summary

Areas receiving the most market attention in the premium segment (>90K AED),
ranked by total transaction count with key demand indicators:

| AREA_EN                           |   Total_Txns |   Avg_Rent |   Median_Rent |   Max_Rent |   New |   Renewed | Top_Project                                  |   New_Pct |
|:----------------------------------|-------------:|-----------:|--------------:|-----------:|------:|----------:|:---------------------------------------------|----------:|
| Burj Khalifa                      |         4146 |     254332 |        185000 |   12000000 |  2430 |      1716 | BURJ PARK V                                  |      58.6 |
| Al Khairan First                  |         3718 |     148303 |        135000 |     680000 |  2389 |      1329 | Creek Beach - Savanna-Cedar-Mangrove         |      64.3 |
| Jabal Ali Industrial First        |         2937 |    4587504 |       2145480 |   16100000 |  2016 |       921 | N/A                                          |      68.6 |
| Marsa Dubai                       |         2839 |     194683 |        146108 |    3600000 |  1508 |      1331 | DAMAC HEIGHTS                                |      53.1 |
| Dubai Investment Park Second      |         2515 |    2562149 |       1950000 |    6895200 |   929 |      1586 | RITAJ                                        |      36.9 |
| Business Bay                      |         2469 |     171346 |        130000 |   10257500 |  1578 |       891 | AL HABTOOR CITY                              |      63.9 |
| Al Barsha South Fourth            |         1568 |    1094649 |        120000 |    9000000 |  1213 |       355 | Binghatti Royale                             |      77.4 |
| Jabal Ali First                   |         1427 |     713797 |        170000 |    3661420 |   553 |       874 | AL FURJAN                                    |      38.8 |
| Al Thanyah Fifth                  |         1105 |     201249 |        135000 |    3481283 |   556 |       549 | JUMEIRAH HEIGHTS CLUSTERS                    |      50.3 |
| Dubai Investment Park First       |         1099 |     683291 |        446400 |    2181600 |   277 |       822 | GREEN COMMUNITY  WEST-  EXTENSION- PHASE III |      25.2 |
| Hadaeq Sheikh Mohammed Bin Rashid |         1022 |     242508 |        175000 |    3989276 |   627 |       395 | PARK RIDGE                                   |      61.4 |
| Palm Jumeirah                     |          891 |     500223 |        247538 |    6500000 |   511 |       380 | DUSIT EMIRATES SARAY                         |      57.4 |
| Al Merkadh                        |          840 |     190998 |        120000 |    7000000 |   598 |       242 | Sobha Hartland - The Crest                   |      71.2 |
| Madinat Al Mataar                 |          760 |     575185 |        125000 |    4085000 |   482 |       278 | Parkside 2                                   |      63.4 |
| Wadi Al Safa 5                    |          756 |     215501 |        172000 |    1086000 |   449 |       307 | Villanova Amaranta                           |      59.4 |
| Me'Aisem First                    |          697 |     364187 |        135000 |    3190504 |   468 |       229 | ALANDALUS                                    |      67.1 |
| Al Hebiah Fifth                   |          613 |    2327176 |       3791261 |    3791261 |   521 |        92 | REMRAAM                                      |      85   |
| Al Thanyah Third                  |          588 |     167923 |        150000 |    1000000 |   250 |       338 | The Hills                                    |      42.5 |
| Al Yelayiss 2                     |          532 |     140930 |        144000 |     365000 |   270 |       262 | NOOR TOWNHOUSES                              |      50.8 |
| Madinat Hind 4                    |          512 |     175207 |        110000 |   27900000 |   330 |       182 | DAMAC HILLS (2) - PACIFICA                   |      64.5 |
| Al Thanayah Fourth                |          481 |     372181 |        210000 |   20000000 |   195 |       286 | Emirates Living - Springs 2                  |      40.5 |
| Al Thanyah First                  |          468 |     196551 |        125000 |    1080000 |   279 |       189 | TWO TOWERS                                   |      59.6 |
| Nadd Hessa                        |          449 |     355919 |        159390 |    1814400 |   149 |       300 | ALTIA ONE                                    |      33.2 |
| Al Warsan Second                  |          447 |    2880245 |       3300000 |    3750000 |   188 |       259 | N/A                                          |      42.1 |
| Wadi Al Safa 3                    |          441 |    9033307 |      16275000 |   16275000 |   145 |       296 | THE FIELDS AT D11 - MBRMC                    |      32.9 |
