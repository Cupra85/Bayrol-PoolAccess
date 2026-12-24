# Datenpunkte – Automatic (SALT und Cl-pH)

Firmwarestand der Tabelle: **v2.50 (260203-0001)**. Insgesamt **673** Datenpunkte.

Spalte *gesendet*: der Datenpunkt steht in der Senderliste der Firmware. Spalte *geprüft*: an einem realen Gerät bestätigt.

Beschriftungen: **629** aus der Gerätefirmware, **44** aus dem internen Bezeichner gebildet (Spalte *Name*).

| Thema | Schlüssel | Bezeichnung (de) | Bezeichnung (en) | Name | Plattform | Einheit | Bereich | Werkswert | schreibbar | gesendet | geprüft | Variante |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `1` | `status` | Gerätestatus | Device status | Firmware | sensor |  |  |  | – | ja | ja | both |
| `4.2` | `ph_setpoint` | Gewünschter pH-Wert im Becken | Desired pH level in the pool | Firmware | number | pH | 6.2 … 8.2 | 7.2 | ja | – | ja | beide |
| `4.3` | `ph_upper_limit` | Warnmeldung bei pH-Wert über | Warning message if pH reading above | Firmware | number | pH | 7.2 … 8.7 | 7.7 | ja | – | ja | beide |
| `4.4` | `ph_lower_limit` | Warnmeldung bei pH-Wert unter | Warning message if pH reading below | Firmware | number | pH | 5.7 … 7.2 | 6.7 | ja | – | ja | beide |
| `4.5` | `ph_dos_time` | Zeitintervall für Dosierüberwachung | Time interval for automatic pH monitoring | Firmware | number | min | 60 … 600 | 60 | ja | – | ja | beide |
| `4.6` | `ph_in_pool` | pH-Messwert im Becken | pH measurement in the pool | Firmware | number | pH | 6.0 … 8.0 | 7.2 | ja | – | ja | beide |
| `4.7` | `cal_ph_buffer_1` | pH-Wert der Pufferlösung | pH value of the buffer solution | Firmware | number | pH | 5.0 … 9.0 | 7.0 | ja | – | ja | beide |
| `4.8` | `cl_setpoint` | Gewünschter Chlorwert im Becken (DPD1) | Desired level of chlorine in the pool (DPD1) | Firmware | number | mg/l | 0.3 … 3.0 | 0.7 | ja | – | ja | beide |
| `4.9` | `cl_dpd` | Chlorwert im Becken (DPD1) | Current level of chlorine in the pool (DPD1) | Firmware | number | mg/l | 0.0 … 5.0 | 0.0 | ja | – | ja | beide |
| `4.10` | `pool_volume` | Beckenvolumen (pool volume) | Pool volume (pool volume) | Firmware | number | m³ | 1 … 140 | 40 | ja | – | ja | beide |
| `4.11` | `pool_temp` | Beckentemperatur | Pool temperature | Firmware | number | °C | 5 … 40 | 28 | ja | – | ja | beide |
| `4.12` | `add_cl_dos_time` | Chlor-Dosierung starten für | Start chlorine dosing for | Firmware | number | min | 1 … 60 | 15 | ja | – | ja | cl-ph |
| `4.13` | `man_dos_mv_time` | Dauer der Hand-Dosierung (man dos mv time) | Duration of the manual dosing (man dos mv time) | Firmware | number | min | 1 … 60 | 15 | ja | – | ja | beide |
| `4.14` | `man_dos_mv_delta` | Chlorwert erhöhen um | Increase chlorine level by | Firmware | number | mg/l | 0.0 … 3.0 | 0.5 | ja | – | ja | beide |
| `4.15` | `man_dos_ph_minus_time` | Dauer der Hand-Dosierung (man dos ph minus time) | Duration of the manual dosing (man dos ph minus time) | Firmware | number | min | 1 … 60 | 15 | ja | – | ja | beide |
| `4.16` | `man_dos_ph_minus_delta` | pH-Wert absenken um | Reduce pH level by | Firmware | number | pH | 0.0 … 1.0 | 0.5 | ja | – | ja | beide |
| `4.17` | `man_dos_ph_plus_time` | Dauer der Hand-Dosierung (man dos ph plus time) | Duration of the manual dosing (man dos ph plus time) | Firmware | number | min | 1 … 60 | 15 | ja | – | – | unbestimmt |
| `4.18` | `man_dos_ph_plus_delta` | pH-Wert erhöhen um | Increase pH level by | Firmware | number | pH | 0.0 … 1.0 | 0.5 | ja | – | – | unbestimmt |
| `4.19` | `hw_cal_offset_ph` | HW Kalibrierung Offset pH | HW calibration pH offset | Firmware | number | mV | -60.0 … 60.0 | 0.0 | ja | – | ja | beide |
| `4.20` | `hw_cal_factor_ph` | HW Kalibrierung Faktor pH | HW calibration pH factor | Firmware | number | % | 90.0 … 110.0 | 100.0 | ja | – | ja | beide |
| `4.21` | `cal_ph_offset` | Kalibrierdaten pH Offset | pH calibration offset | Firmware | number | pH | -1.0 … 1.0 | 0.0 | ja | – | ja | beide |
| `4.22` | `cal_ph_slope` | Kalibrierdaten pH Steilheit | pH electrode slope | Firmware | number | mV/pH | 50.0 … 70.0 | 56.2 | ja | – | ja | beide |
| `4.23` | `hw_cal_offset_mv` | HW Kalibrierung Offset mV | HW calibration mV offset | Firmware | number | mV | -50 … 50 | 0 | ja | – | ja | beide |
| `4.24` | `hw_cal_factor_mv` | HW Kalibrierung Faktor mV | HW calibration mV factor | Firmware | number | % | 90.0 … 110.0 | 100.0 | ja | – | ja | beide |
| `4.25` | `cal_mv_offset` | Kalibrierdaten mV Offset | Redox calibration offset | Firmware | number | mV | -100 … 100 | 0 | ja | – | ja | beide |
| `4.26` | `mv_upper_limit` | Warnmeldung bei Redoxwert über | Warning message if redox reading above | Firmware | number | mV | 500 … 995 | 800 | ja | – | ja | beide |
| `4.27` | `mv_lower_limit` | Warnmeldung bei Redoxwert unter | Warning message if redox reading below | Firmware | number | mV | 200 … 850 | 620 | ja | – | ja | beide |
| `4.28` | `mv_setpoint` | Sollwert für die Redox-Regelung | Setpoint for redox control | Firmware | number | mV | 400 … 950 | 720 | ja | – | ja | beide |
| `4.29` | `mv_dos_time` | Zeitintervall für Redoxüberwachung | Time interval for redox monitoring | Firmware | number | min | 60 … 600 | 60 | ja | – | ja | beide |
| `4.30` | `mv_dos_delta` | Annäherung für Redoxüberwachung | Approximation for redox monitoring | Firmware | number | mV | 0 … 20 | 3 | ja | – | ja | beide |
| `4.31` | `cal_mv_buffer` | Redoxwert der Pufferlösung | Redox value of the buffer solution | Firmware | number | mV | 400 … 950 | 465 | ja | – | ja | beide |
| `4.32` | `pump_capacity_ph` | Dosierleistung der pH-Pumpe (pump capacity ph) | Dosing capacity of the pH pump (pump capacity ph) | Firmware | number | l/h | 0.3 … 6.0 | 2.2 | ja | – | ja | beide |
| `4.33` | `pump_capacity_mv` | Dosierleistung der Chlor-Pumpe (pump capacity mv) | Dosing capacity of the chlorine pump (pump capacity mv) | Firmware | number | l/h | 0.3 … 6.0 | 2.2 | ja | – | ja | cl-ph |
| `4.34` | `ph_dos_delta` | Annäherung für Dosierüberwachung | Approximation for automatic pH monitoring | Firmware | number | pH | 0.0 … 0.2 | 0.03 | ja | – | ja | beide |
| `4.35` | `suction_runtime_in_min` | Gewünschte Pumpen-Laufzeit | Desired pH pump runtime | Firmware | number | min | 1 … 5 | 1 | ja | – | ja | beide |
| `4.36` | `rinse_time` | Spüldauer | Rinse time | Firmware | number | min | 1 … 5 | 5 | ja | – | ja | beide |
| `4.37` | `start_delay` | Einschalt-Verzögerung | Start delay (start delay) | Firmware | number | min | 0 … 60 | 5 | ja | – | ja | beide |
| `4.38` | `ph_dos_cycle` | Dosierzyklus (Zeit Pumpe EIN/AUS) (ph dos cycle) | Dosing cycle (pump ON/OFF time) (ph dos cycle) | Firmware | number | s | 15 … 300 | 60 | ja | – | ja | beide |
| `4.39` | `mv_dos_cycle` | Dosierzyklus (Zeit Pumpe EIN/AUS) (mv dos cycle) | Dosing cycle (pump ON/OFF time) (mv dos cycle) | Firmware | number | s | 15 … 300 | 60 | ja | – | ja | beide |
| `4.40` | `ph_base_p_range` | Basis p-Bereich pH ( 40m³ \| 2.2l/h \| normal ) | Basis p-Bereich pH ( 40m³ \| 2.2l/h \| normal ) | Firmware | number | pH | 0.1 … 5.0 | 1.6 | ja | – | ja | beide |
| `4.41` | `mv_base_p_range_se` | Basis p-Bereich mV ( 40m³ \| 13g/h \| normal ) | Basis p-Bereich mV ( 40m³ \| 13g/h \| normal ) | Firmware | number | mV | 0 … 300 | 10 | ja | – | ja | salt |
| `4.42` | `ph_base_min_dos_rate` | Basis Min. Dos. pH ( 40m³ \| 2.2l/h \| normal ) | Basis Min. Dos. pH ( 40m³ \| 2.2l/h \| normal ) | Firmware | number | % | 1 … 50 | 10 | ja | – | ja | beide |
| `4.43` | `mv_base_min_dos_rate_se_not_used` | Basis Min. Dos. mV ( 40m³ \| 13g/h \| normal ) | Base min. dos. mV ( 40m³ / 13g/h / normal ) | Firmware | number | % | 1 … 50 | 20 | ja | – | ja | salt |
| `4.44` | `mv_filtered` | Redoxwert als Sollwert übernehmen | Accept redox reading as setpoint | Firmware | number | mV | 0 … 995 | 650 | ja | – | ja | beide |
| `4.45` | `ph_man_dos_base_time` | Basis Hand-Dos. pH ( 10m³ \| 2,2l/h \| 0,1pH ) | Basis Hand-Dos. pH ( 10m³ \| 2,2l/h \| 0,1pH ) | Firmware | number | s | 0 … 300 | 150 | ja | – | ja | beide |
| `4.46` | `mv_man_dos_base_time_se` | Basis Hand-Dos. Cl ( 10m³ \| 13g/h \| 0,1mg/l ) | Basis Hand-Dos. Cl ( 10m³ \| 13g/h \| 0,1mg/l ) | Firmware | number | s | 0 … 3600 | 240 | ja | – | ja | salt |
| `4.47` | `ph_dos_normal_per_cent` | Dosiermenge 'normal' anpassen (pH) | Adjust 'normal' dosing amount (pH) | Firmware | number | % | 20 … 300 | 100 | ja | – | ja | beide |
| `4.48` | `mv_dos_normal_per_cent_se` | Produktionsleistung 'normal' anpassen | Adjust 'normal' production level | Firmware | number | % | 20 … 300 | 100 | ja | – | ja | salt |
| `4.49` | `cal_t_pool` | Pool-Temperatur (Thermometer) | Pool temperature (thermometer) | Firmware | number | °C | 0.0 … 50.0 | 28.0 | ja | – | ja | beide |
| `4.50` | `xxx_se_timer_runtime` | Salzelektrolyse Laufzeit des Zeitgebers | Salt electrolysis timer runtime | abgeleitet | number | min | 0 … 300 | 60 | ja | – | ja | salt |
| `4.51` | `se_polarity_cycle` | Polaritätswechsel nach | Polarity change after | Firmware | number | min | 60 … 480 | 300 | ja | – | ja | salt |
| `4.52` | `se_salt_warning_limit` | Vorwarngrenze Salzgehalt | Salt level warning | Firmware | sensor | g/l | 0.0 … 10.0 | 2.5 | – | – | ja | salt |
| `4.53` | `se_salt_low_limit` | Zellschutz-Betrieb, wenn Salzgehalt unter | Cell protection mode, if salt level below | Firmware | sensor | g/l | 1.5 … 5.0 | 1.5 | – | – | ja | salt |
| `4.54` | `se_t_low_limit` | Zellschutz-Betrieb, wenn Temperatur unter | Cell protection mode, if temperature below | Firmware | sensor | °C | 10.0 … 15.0 | 12.0 | – | – | ja | salt |
| `4.55` | `cal_salt_pool` | Tatsächlicher Salz-Gehalt im Pool | Real salt level in the pool | Firmware | number | g/l | 1.0 … 35.0 | 3.5 | ja | – | ja | salt |
| `4.56` | `cal_salt_offset` | Offset Salzmessung | Salt measurement calibration offset | Firmware | number | g/l | -10.0 … 10.0 | 0.0 | ja | – | ja | salt |
| `4.57` | `cal_cond_pool` | Leitfähigkeit im Pool (Hand-Messung) | Conductivity in the pool (manual measurement) | Firmware | number | mS/cm | 1.0 … 60.0 | 6.0 | ja | – | ja | salt |
| `4.58` | `cal_cond_offset` | Offset Leitfähigkeit | Conductivity calibration offset | Firmware | number | mS/cm | -10.0 … 10.0 | 0.0 | ja | – | ja | salt |
| `4.59` | `cal_t_offset` | Offset Temperatur | Temperature calibration offset | Firmware | number | °C | -10.0 … 10.0 | 0.0 | ja | – | ja | beide |
| `4.60` | `hw_cal_offset_t` | HW Kalibrierung Offset Temperatur | HW Kalibrierung Offset Temperatur | Firmware | number | Ohm | -50.0 … 50.0 | 0.0 | ja | – | – | unbestimmt |
| `4.61` | `hw_cal_factor_t` | HW Kalibrierung Faktor Temperatur | HW Kalibrierung Faktor Temperatur | Firmware | number | % | 90.0 … 110.0 | 100.0 | ja | – | – | unbestimmt |
| `4.62` | `hw_cal_offset_cond` | HW Kalibrierung Offset Leitfähigkeit | HW Kalibrierung Offset Leitfähigkeit | Firmware | number | mV | -500 … 500 | 0 | ja | – | ja | salt |
| `4.63` | `hw_cal_factor_cond` | HW Kalibrierung Faktor Leitfähigkeit | HW Kalibrierung Faktor Leitfähigkeit | Firmware | number | % | 50.0 … 200.0 | 100.0 | ja | – | ja | salt |
| `4.64` | `se_test_power` | Produktionsleistung Salzelektrolyse | Production rate salt electrolysis | Firmware | number | % | 15 … 100 | 100 | ja | – | ja | salt |
| `4.65` | `xxx_se_test_cycle_time` | Salzelektrolyse Testzyklusdauer | Salt electrolysis test cycle time | abgeleitet | number | min | 1 … 10 | 1 | ja | – | ja | salt |
| `4.66` | `se_min_power` | Mindest-Produktionsleistung | Minimum production rate when ON | Firmware | number | % | 15 … 100 | 100 | ja | – | – | unbestimmt |
| `4.67` | `sw_version` | Sw version | Sw version | Firmware | number |  | 0.0 … 5.0 | 2.5 | ja | – | ja | beide |
| `4.68` | `sw_date` | Sw date | Sw date | Firmware | number |  | 0 … 99999999 | 260203 | ja | – | ja | beide |
| `4.69` | `time_h` | time.hours | time.hours | Firmware | number |  | 0 … 23 | 12 | ja | – | ja | beide |
| `4.70` | `time_min` | time.minutes | time.minutes | Firmware | number |  | 0 … 59 | 0 | ja | – | ja | beide |
| `4.71` | `time_s` | time.seconds (not published, also not on request) | time.seconds (not published, also not on request) | Firmware | number |  | 0 … 59 | 0 | ja | – | ja | beide |
| `4.72` | `date_d` | date.day | date.day | Firmware | number |  | 1 … 31 | 11 | ja | – | ja | beide |
| `4.73` | `date_m` | date.month | date.month | Firmware | number |  | 1 … 12 | 5 | ja | – | ja | beide |
| `4.74` | `date_y` | date.year | date.year | Firmware | number |  | 20 … 50 | 20 | ja | – | ja | beide |
| `4.75` | `se_constant_power` | Produktionsleistung im Konstant Mode | Production rate in Constant mode | Firmware | number | % | 15 … 100 | 100 | ja | – | ja | beide |
| `4.76` | `xxx_se_manual_polarity_cycle` | Salzelektrolyse Umpolzyklus von Hand | Salt electrolysis manual polarity cycle | abgeleitet | number | min | 0 … 1440 | 300 | ja | – | ja | beide |
| `4.77` | `se_manual_runtime_in_min` | Produktion stoppen nach | Stop time-limited production after | Firmware | number | min | 1 … 1440 | 60 | ja | – | ja | salt |
| `4.78` | `ph` | pH | pH reading | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.79` | `ph_display` | Aktuelle pH-Anzeige | Current pH reading | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.80` | `ph_pool` | Beckenmessung | pH reading (pool measurement mode) | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.81` | `ph_buffer` | Puffer | pH reading (buffer calibration mode) | Firmware | sensor | pH | 0.0 … 9.9 | 7.0 | – | – | ja | beide |
| `4.82` | `redox` | Redox | Redox | abgeleitet | sensor | mV | 0 … 999 | 720 | – | – | ja | beide |
| `4.83` | `mv_display` | Aktuelle Redox-Anzeige | Current redox reading | Firmware | sensor | mV | 0 … 999 | 720 | – | – | ja | beide |
| `4.84` | `mv_filtered_84` | Redox (mv filtered 84) | Redox reading (filtered) | Firmware | sensor | mV | 0 … 999 | 720 | – | – | ja | beide |
| `4.85` | `add_cl_dos_rest_time` | Restzeit (add cl dos rest time) | Additional chlorine dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | ja | beide |
| `4.86` | `man_dos_mv_rest_time` | Restzeit (man dos mv rest time) | Manual chlorine/redox dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | ja | beide |
| `4.87` | `man_dos_ph_minus_rest_time` | Restzeit (man dos ph minus rest time) | Manual pH-Minus dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | ja | beide |
| `4.88` | `man_dos_ph_plus_rest_time` | Restzeit (man dos ph plus rest time) | Manual pH-Plus dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | – | unbestimmt |
| `4.89` | `ph_dos_rate` | Dosierung (ph dos rate) | Dosing (ph dos rate) | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.90` | `mv_dos_rate` | Dosierung (mv dos rate) | Dosing (mv dos rate) | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.91` | `se_production_rate` | Produktion (se production rate) | Production | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | salt |
| `4.92` | `delay_rest_time` | Restdauer der Einschalt-Verzögerung | Start delay remaining time | Firmware | sensor | min | 0 … 240 | 5 | – | – | ja | beide |
| `4.93` | `suction_rest_time` | Restzeit (suction rest time) | Priming (suction): ready in | Firmware | sensor | min | 0 … 3 | 3 | – | – | ja | beide |
| `4.94` | `rinse_rest_time` | Restzeit (rinse rest time) | Rinsing: ready in | Firmware | sensor | min | 0 … 5 | 5 | – | – | ja | beide |
| `4.95` | `add_cl_wait_rest_time` | Restzeit (add cl wait rest time) | Additional chlorine dosing wait: ready in | Firmware | sensor | min | 0 … 10 | 5 | – | – | ja | beide |
| `4.96` | `ph_dos_monitoring_cycle` | Dos. Zeit pH | pH dosing monitoring: cycle time | Firmware | sensor | min | 0 … 3000 | 60 | – | – | ja | beide |
| `4.97` | `mv_dos_monitoring_cycle` | Dos. Zeit mV | Redox dosing monitoring: cycle time | Firmware | sensor | min | 0 … 3000 | 60 | – | – | ja | beide |
| `4.98` | `temperature` | Temp. | Temp. | Firmware | sensor | °C | -10.0 … 50.0 | 28.0 | – | – | ja | beide |
| `4.99` | `t_display` | Aktuelle Temperatur-Anzeige | Current temperature reading | Firmware | sensor | °C | -10.0 … 50.0 | 28.0 | – | – | ja | beide |
| `4.100` | `salt` | Salz (salt) | Salt | Firmware | sensor | g/l | 0.0 … 50.0 | 3.5 | – | – | ja | salt |
| `4.101` | `salt_display` | Aktuelle Anzeige Salzgehalt | Current salt level reading | Firmware | sensor | g/l | 0.0 … 50.0 | 3.5 | – | – | ja | salt |
| `4.102` | `cond` | Leitfähigkeit (cond) | Conductivity | Firmware | sensor | mS/cm | 0.0 … 60.0 | 6.0 | – | – | ja | salt |
| `4.103` | `cond_display` | Aktuelle Anzeige Leitfähigkeit | Current conductivity reading | Firmware | sensor | mS/cm | 0.0 … 60.0 | 6.0 | – | – | ja | salt |
| `4.104` | `se_voltage` | Zellen-Spannung | Cell voltage | Firmware | sensor | V | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.105` | `se_current` | Zellen-Strom | Cell current | Firmware | sensor | A | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.106` | `se_power` | Zellen-Leistung | Salt electrolysis cell power (not filled by the device, stays 0 while the cell produces) | Firmware | sensor | W | 0 … 2000 | 0 | – | – | ja | salt |
| `4.107` | `u_bat` | Interne Batteriespannung | Internal battery voltage | Firmware | sensor | V | 0.0 … 5.0 | 0.0 | – | – | ja | beide |
| `4.108` | `se_test_cycle_rest_time` | Polaritätswechsel in (se test cycle rest time) | Polarity reversal in | Firmware | sensor |  | 0 … 600 | 0 | – | – | ja | salt |
| `4.109` | `sw_version_109` | Aktuelle Software-Version | Current software version | Firmware | sensor |  | 0.0 … 5.0 | 2.5 | – | – | ja | beide |
| `4.110` | `sw_date_110` | Aktueller Software Date Code | Current software date code | Firmware | sensor |  | 0 … 99999999 | 260203 | – | – | ja | beide |
| `4.111` | `se_rest_time` | Stopp der Produktion in | Stop production in | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.112` | `se_cycle_rest_time` | Polaritätswechsel in (se cycle rest time) | Next automatic polarity reversal in | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.113` | `logging_cycle` | Speicherung der Log-Daten alle | Store logging data every | Firmware | number | min | 1 … 60 | 5 | ja | – | ja | beide |
| `4.114` | `max_current_5_plates` | Max. Strom 5-Blatt-Zelle | Max. current 5-plates cell | Firmware | number | A | 5.0 … 15.0 | 9.2 | ja | – | ja | salt |
| `4.115` | `max_current_7_plates` | Max. Strom 7-Blatt-Zelle | Max. current 7-plates cell | Firmware | number | A | 5.0 … 15.0 | 13.0 | ja | – | ja | salt |
| `4.116` | `ph_manual_runtime_in_min` | Zeitbegrenzte Dosierung beenden nach (ph manual runtime in min) | Stop time-limited dosing after (ph manual runtime in min) | Firmware | number | min | 1 … 30 | 5 | ja | – | ja | beide |
| `4.117` | `ph_manual_limit` | Zeitbegrenzte Dosierung beenden bei pH-Wert | Stop time-limited dosing at a pH value of | Firmware | number | pH | 6.5 … 7.5 | 7.0 | ja | – | ja | beide |
| `4.118` | `mv_switch_on_level` | Gewünschter Redoxbereich \| Minimum | Desired redox range / minimum | Firmware | number | mV | 200 … 950 | 700 | ja | – | – | unbestimmt |
| `4.119` | `ram_se_time_since_last_reversal_in_s` | Zeit seit letztem Polaritätswechsel | Time since last polarity reversal | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.120` | `ram_se_op_time_in_min` | Betriebsstunden Zelle | Cell operating hours | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.121` | `ram_se_op_time_a_in_min` | Betriebsstunden Zelle (Polarität A) | Cell operating hours (polarity A) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.122` | `ram_se_op_time_b_in_min` | Betriebsstunden Zelle (Polarität B) | Cell operating hours (polarity B) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.123` | `t_set` | Soll-Temp. | Desired temp. | Firmware | number | °C | 4.0 … 40.0 | 28.0 | ja | – | ja | beide |
| `4.124` | `t_upper_limit` | T upper limit | T upper limit | Firmware | number | °C | 3.0 … 5.0 | 4.0 | ja | – | ja | beide |
| `4.125` | `se_plus_cl_delta_daily` | Chlor-Erhöhung durch tägliche plus+ Zyklen | Chlorine increase by daily plus+ cycle | Firmware | number | mg/l | 0.1 … 0.4 | 0.2 | ja | – | – | unbestimmt |
| `4.126` | `progress_percent` | Progress percent | Progress percent | abgeleitet | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.127` | `progress_s` | Progress s | Progress s | abgeleitet | sensor | s | 0 … 60 | 0 | – | – | ja | beide |
| `4.128` | `progress_min` | Progress min | Progress min | abgeleitet | sensor | min | 0 … 15 | 0 | – | – | ja | beide |
| `4.129` | `guest_guest` | Gast → Gast (guest guest) | Guest → Guest (guest guest) | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.130` | `guest_user` | Gast → Benutzer (guest user) | Guest → User (guest user) | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.131` | `user_user` | View = user / edit = user | View = user / edit = user | Firmware | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.132` | `user_service` | View = user / edit = service | View = user / edit = service | Firmware | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.133` | `customer_iel` | Zugriffsebene Kunde und IEL (customer iel) | Access level customer and IEL (customer iel) | Firmware | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.134` | `guest` | Guest (guest) | Guest (guest) | abgeleitet | sensor | min | 0 … 15 | 15 | – | – | ja | beide |
| `4.135` | `user` | User (user) | User (user) | abgeleitet | sensor | min | 0 … 15 | 15 | – | – | ja | beide |
| `4.136` | `se_test_cycle_time_in_s` | Produktionsdauer Salzelektrolyse | Production time salt electrolysis | Firmware | number | s | 10 … 60 | 10 | ja | – | ja | salt |
| `4.137` | `salt_level_in_pool` | Gemessener Salzgehalt im Becken | Measured salt level in the pool | Firmware | sensor | g/l | 0.0 … 50.0 | 1.0 | – | – | ja | salt |
| `4.138` | `salt_to_add` | Benötigte Salzmenge | Amount of salt to add | Firmware | sensor |  | 0.0 … 999.9 | 50.0 | – | – | ja | salt |
| `4.139` | `ph_pump_progress_in_s` | Laufzeit der pH-Pumpe | Laufzeit der pH-Pumpe | Firmware | sensor | s | 0 … 300 | 0 | – | – | – | unbestimmt |
| `4.140` | `ph_cal_progress_in_s` | Messung läuft… (ph cal progress in s) | Messung läuft… (ph cal progress in s) | Firmware | sensor | s | 0 … 15 | 0 | – | – | ja | beide |
| `4.141` | `se_cover_factor` | Faktor bei geschlossener Poolabdeckung | Production rate factor when pool cover is closed | Firmware | number | % | 0 … 100 | 50 | ja | – | ja | beide |
| `4.142` | `mv_cal_progress_in_s` | Messung läuft… (mv cal progress in s) | Messung läuft… (mv cal progress in s) | Firmware | sensor | s | 0 … 15 | 0 | – | – | ja | beide |
| `4.143` | `daily_filter_time` | Tägliche Filterlaufzeit | Daily filtration time | Firmware | number |  | 0.0 … 24.0 | 8.0 | ja | – | ja | beide |
| `4.144` | `salt_preferred_level` | Bevorzugter Salzgehalt im Becken (salt preferred level) | Preferred salt level in the pool (salt preferred level) | Firmware | number | g/l | 1.5 … 40.0 | 2.0 | ja | – | ja | salt |
| `4.145` | `min_daily_filter_time` | Empfohlene tägliche Umwälzdauer | Recommended min. daily filtration time | Firmware | sensor |  | 1 … 24 | 8 | – | – | ja | salt |
| `4.146` | `se_proposed_production_rate` | Empfohlene Produktionsleistung | Recommended production rate | Firmware | sensor | % | 15 … 100 | 100 | – | – | ja | salt |
| `4.147` | `se_daily_production` | Erwartete tägliche Chlor-Produktion | Estimated daily chlorine production | Firmware | sensor | mg/l | 0.0 … 10.0 | 1.0 | – | – | ja | salt |
| `4.148` | `se_safe_mode_daily_production` | Tägliche Chlorproduktion im Safe Mode | Desired daily chlorine production in safe mode | Firmware | number | mg/l | 0.0 … 1.0 | 0.5 | ja | – | – | unbestimmt |
| `4.149` | `se_manual_power` | Produktionsleistung | Production rate | Firmware | number | % | 15 … 100 | 100 | ja | – | ja | salt |
| `4.150` | `se_manual_limit` | Produktion stoppen bei einem Redoxwert von | Stop time-limited production at a redox value of | Firmware | number | mV | 400 … 950 | 720 | ja | – | – | unbestimmt |
| `4.151` | `invisible` | This item should be invisible | This item should be invisible | Firmware | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.152` | `ph_manual_progress_in_min` | Fortschritt der zeitbegrenzten Dosierung (ph manual progress in min) | Fortschritt der zeitbegrenzten Dosierung (ph manual progress in min) | Firmware | sensor | min | 0 … 1440 | 0 | – | – | – | unbestimmt |
| `4.153` | `ph_pause_progress_in_min` | Fortschritt der Pause (ph pause progress in min) | Fortschritt der Pause (ph pause progress in min) | Firmware | sensor |  | 0 … 2880 | 0 | – | – | – | unbestimmt |
| `4.154` | `xxx_ph_pause_progress_in_h` | Fortschritt der Pause (xxx ph pause progress in h) | Fortschritt der Pause (xxx ph pause progress in h) | Firmware | sensor |  | 0 … 480 | 0 | – | – | – | unbestimmt |
| `4.155` | `ram_se_boost_progress_in_min` | Fortschritt BOOST Mode | BOOST mode elapsed time | Firmware | sensor |  | -1 … 4320 | -1 | – | – | ja | salt |
| `4.156` | `se_manual_progress_in_min` | Fortschritt der zeitbegrenzten Dosierung (se manual progress in min) | Time-limited production progress | Firmware | sensor |  | 0 … 1440 | 0 | – | – | ja | salt |
| `4.157` | `se_pause_progress_in_min` | Fortschritt der Pause (se pause progress in min) | Salt electrolysis pause elapsed time | Firmware | sensor |  | 0 … 2880 | 0 | – | – | ja | salt |
| `4.158` | `mv_deadzone` | Zulässige Abweichung vom Sollwert (Totzone) | Accepted drop of the redox reading (dead zone) | Firmware | number | mV | 5 … 50 | 20 | ja | – | – | unbestimmt |
| `4.159` | `mv_stop_plus_limit` | Stop Plus+ Zyklen bei Sollwertüberschreitung um | Stop plus+ cycles if redox exceeds setpoint by | Firmware | number | mV | 5 … 100 | 20 | ja | – | – | unbestimmt |
| `4.160` | `display_on_level` | Display on level | Display on level | Firmware | number | % | 10 … 100 | 100 | ja | – | ja | beide |
| `4.161` | `display_dim_level` | Display dimming level | Display dimming level | Firmware | number | % | 10 … 50 | 25 | ja | – | ja | beide |
| `4.162` | `se_plus_cl_delta_weekly` | Chlor-Erhöhung durch wöchentliche plus+ Zyklen | Chlorine increase by weekly plus+ cycle | Firmware | number | mg/l | 0.1 … 2.0 | 1.0 | ja | – | – | unbestimmt |
| `4.163` | `pool_volume_init` | Beckenvolumen (pool volume init) | Pool volume (pool volume init) | Firmware | number | m³ | 1 … 140 | 40 | ja | – | ja | beide |
| `4.164` | `salt_preferred_level_init` | Bevorzugter Salzgehalt im Becken (salt preferred level init) | Preferred salt level in the pool (salt preferred level init) | Firmware | number | g/l | 1.5 … 40.0 | 2.0 | ja | – | ja | salt |
| `4.165` | `se_t_off_limit` | Elektrolyse stoppt, wenn Temperatur unter | Salt electrolysis switched off, if temperature below (se t off limit) | Firmware | sensor | °C | 1.0 … 15.0 | 3.0 | – | – | ja | salt |
| `4.166` | `se_salt_off_limit` | Elektrolyse stoppen, wenn Salzgehalt unter | Salt electrolysis switched off, if salt level below | Firmware | sensor | g/l | 0.1 … 5.0 | 1.2 | – | – | ja | salt |
| `4.167` | `din_flow` | Digital input: flow (BNC paddle switch) | Digital input: flow (BNC paddle switch) | Firmware | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.168` | `din_level_ph` | Digital input: pH canister level | Digital input: pH canister level | Firmware | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.169` | `din_cover` | Digital input: cover contact | Digital input: cover contact | Firmware | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.170` | `max_current_a` | Max. Strom A | Max. current A | Firmware | sensor | A | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.171` | `max_current_b` | Max. Strom B | Max. current B | Firmware | sensor | A | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.172` | `u_bat_overview` | Batterie | Battery voltage (overview display) | Firmware | sensor | V | 0.0 … 5.0 | 0.0 | – | – | ja | beide |
| `4.173` | `average_production_rate` | Cell average production rate | Cell average production rate | Firmware | number |  | 1 … 50 | 12 | ja | – | ja | salt |
| `4.174` | `average_production_rate_5_plates` | Production rate 5-plates cell | Production rate 5-plates cell | Firmware | number |  | 1 … 50 | 12 | ja | – | ja | salt |
| `4.175` | `average_production_rate_7_plates` | Production rate 7-plates cell | Production rate 7-plates cell | Firmware | number |  | 1 … 50 | 20 | ja | – | ja | salt |
| `4.176` | `ram_power_on_time_in_min` | Gesamt Betriebsstunden Gerät | Device total operating hours | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.177` | `ram_se_op_time_x_power_a_in_min` | Gewichtetete Betriebsstunden Zelle (Pol. A) | Cell weighted operating hours (pol. A) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.178` | `ram_se_op_time_x_power_b_in_min` | Gewichtetete Betriebsstunden Zelle (Pol. B) | Cell weighted operating hours (pol. B) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.179` | `ram_se_plus_time_in_s` | Plus+ Zyklus Timer | Plus+ cycle timer | Firmware | sensor |  | 0 … 34560 | 0 | – | – | ja | salt |
| `4.180` | `ram_se_polarity` | Aktuelle Polarität 0/1 | Current Polarity 0/1 | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.181` | `gas_detection_level` | Empfindlichkeit der Gas-Erkennung | Gas detection sensitivity | Firmware | number | % | 10 … 200 | 100 | ja | – | ja | salt |
| `4.182` | `ph_minus` | pH-Minus | pH reading (pH-Minus context) | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.183` | `ph_plus` | pH-Plus | pH reading (pH-Plus context) | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | – | unbestimmt |
| `4.184` | `salt_block_ph` | Salz (salt block ph) | Salt reading (pH blocking screen) | Firmware | sensor | g/l | 0.0 … 50.0 | 3.5 | – | – | ja | salt |
| `4.185` | `cond_block_ph` | Leitfähigkeit (cond block ph) | Conductivity reading (pH blocking screen) | Firmware | sensor | mS/cm | 0.0 … 60.0 | 6.0 | – | – | ja | salt |
| `4.186` | `last_power_off_duration_in_s` | Last power off duration | Last power off duration | Firmware | sensor | s | 0 … 999999 | 0 | – | – | ja | beide |
| `4.187` | `ram_function_status` | Ram function status | Ram function status | Firmware | sensor |  | 0 … 2147483647 | 0 | – | – | ja | beide |
| `4.188` | `se_op_time_x_power_in_min` | Gewichtetete Betriebsstunden Zelle ( Zeit * % ) | Cell weighted operating hours ( time % %) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.189` | `ram_mv_mon_set_time_in_s` | Redox monitoring timer (setpoint) | Redox monitoring timer (setpoint) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.190` | `ram_timestamp_32_bit_lower` | Timestamp lower 16 bits | Timestamp lower 16 bits | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.191` | `ram_timestamp_32_bit_upper` | Timestamp upper 16 bits | Timestamp upper 16 bits | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.192` | `ph_0_01` | pH reading with 0.01 resolution | pH reading with 0.01 resolution | Firmware | sensor | pH | 0.0 … 9.99 | 7.2 | – | – | ja | beide |
| `4.193` | `ram_mv_mon_rise_time_in_s` | Redox monitoring timer (rise) | Redox monitoring timer (rise) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.194` | `ram_mv_mon_set_active_time_in_s` | Redox monitoring active timer (setpoint) | Redox monitoring active timer (setpoint) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.195` | `ram_mv_mon_rise_active_time_in_s` | Redox monitoring active timer (rise) | Redox monitoring active timer (rise) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.196` | `se_desired_production_rate` | Produktion (se desired production rate) | Desired production rate | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | salt |
| `4.197` | `adc1_delta_old_new` | ADC1 correction from old to new config. | ADC1 correction from old to new config. | Firmware | number |  | -9999 … 9999 | 0 | ja | – | ja | beide |
| `4.198` | `adc1_cal_offset` | Kalibrier-Offset ADC 1 | ADC 1 calibration offset | abgeleitet | number |  | -9999 … 9999 | 0 | ja | – | ja | beide |
| `4.199` | `mv_manual_progress_in_min` | Fortschritt der zeitbegrenzten Dosierung (mv manual progress in min) | Fortschritt der zeitbegrenzten Dosierung (mv manual progress in min) | Firmware | sensor | min | 0 … 1440 | 0 | – | – | ja | cl-ph |
| `4.200` | `mv_pause_progress_in_min` | Fortschritt der Pause (mv pause progress in min) | Fortschritt der Pause (mv pause progress in min) | Firmware | sensor |  | 0 … 2880 | 0 | – | – | ja | cl-ph |
| `4.201` | `mv_manual_runtime_in_min` | Zeitbegrenzte Dosierung beenden nach (mv manual runtime in min) | Stop time-limited dosing after (mv manual runtime in min) | Firmware | number | min | 1 … 30 | 5 | ja | – | ja | cl-ph |
| `4.202` | `mv_manual_limit` | Zeitbegrenzte Dosierung beenden bei Redox-Wert | Stop time-limited dosing at a redox value of | Firmware | number | mV | 500 … 999 | 720 | ja | – | ja | cl-ph |
| `4.203` | `mv_pump_progress_in_s` | Laufzeit der Chlor-Pumpe | Laufzeit der Chlor-Pumpe | Firmware | sensor | s | 0 … 300 | 0 | – | – | ja | cl-ph |
| `4.204` | `mv` | Redox (mv) | Redox reading | Firmware | sensor | mV | 0 … 999 | 720 | – | – | ja | cl-ph |
| `4.205` | `din_level_cl` | Digital input: chlorine canister level | Digital input: chlorine canister level | Firmware | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.206` | `din_flow_230` | Digital input: flow (230V~ signal) | Digital input: flow (230V~ signal) | Firmware | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.207` | `mv_base_p_range_cl` | Basis p-Bereich mV ( 40m³ \| 2.2l/h \| normal ) | Basis p-Bereich mV ( 40m³ \| 2.2l/h \| normal ) | Firmware | number | mV | 0 … 300 | 160 | ja | – | ja | cl-ph |
| `4.208` | `mv_base_min_dos_rate_cl` | Basis Min. Dos. mV ( 40m³ \| 2.2l/h \| normal ) | Basis Min. Dos. mV ( 40m³ \| 2.2l/h \| normal ) | Firmware | number | % | 1 … 50 | 10 | ja | – | ja | cl-ph |
| `4.209` | `mv_dos_normal_per_cent_cl` | Dosiermenge 'normal' anpassen (Redox) | Adjust 'normal' dosing amount (redox) | Firmware | number | % | 20 … 300 | 100 | ja | – | ja | cl-ph |
| `4.210` | `mv_man_dos_base_time_cl` | Basis Hand-Dos. Cl ( 10m³ \| 2,2l/h \| 0,1mg/l ) | Basis Hand-Dos. Cl ( 10m³ \| 2,2l/h \| 0,1mg/l ) | Firmware | number | s | 0 … 3600 | 150 | ja | – | ja | cl-ph |
| `4.211` | `no_of_eventlog_events` | No of eventlog events | No of eventlog events | abgeleitet | sensor |  | 0 … 9999 | 0 | – | – | ja | beide |
| `4.212` | `no_of_messages` | No. of active messages | No. of active messages | Firmware | sensor |  | 0 … 99 | 0 | – | – | ja | beide |
| `4.213` | `se_t_off_limit_213` | Elektrolyse stoppen, wenn Temperatur unter | Salt electrolysis switched off, if temperature below (se t off limit 213) | Firmware | number | °C | 3 … 20 | 10 | ja | – | ja | salt |
| `4.214` | `cond_u_adc` | Leitfähigkeit ADC Spannung | Conductivity ADC voltage | Firmware | sensor | mV | 0 … 99999 | 500 | – | – | ja | salt |
| `4.215` | `gas_alarm_set_limit` | Gas-Alarm, wenn < | Gas alarm if < | Firmware | sensor | mV | 0 … 99999 | 0 | – | – | ja | salt |
| `4.216` | `gas_alarm_reset_limit` | Gas-Alarm Ende, wenn > | Reset Gas alarm if > | Firmware | sensor | mV | 0 … 99999 | 0 | – | – | ja | salt |
| `4.217` | `pump_capacity_ph_6l` | Dosierleistung der pH-Pumpe (pump capacity ph 6l) | Dosing capacity of the pH pump (pump capacity ph 6l) | Firmware | number | l/h | 0.3 … 6.0 | 4.4 | ja | – | – | unbestimmt |
| `4.218` | `pump_capacity_mv_6l` | Dosierleistung der Chlor-Pumpe (pump capacity mv 6l) | Dosing capacity of the chlorine pump (pump capacity mv 6l) | Firmware | number | l/h | 0.3 … 6.0 | 4.4 | ja | – | ja | cl-ph |
| `4.219` | `hw_cal_offset_cond_correction_v1_60` | HW Kalibrierung Offset Leitfähigkeit v1.60 | HW Kalibrierung Offset Leitfähigkeit v1.60 | Firmware | number | mV | -500 … 500 | 0 | ja | – | ja | salt |
| `4.220` | `t_act` | Aktuelle Temp. | Current temp. | Firmware | sensor | °C | -10.0 … 50.0 | 28.0 | – | – | ja | beide |
| `4.221` | `pump_clock_timer1_start_time` | Startzeit (pump clock timer1 start time) | Start time (pump clock timer1 start time) | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.222` | `pump_clock_timer1_stop_time` | Stoppzeit (pump clock timer1 stop time) | Stoppzeit (pump clock timer1 stop time) | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.223` | `pump_clock_timer1_weekdays` | Wochentage (pump clock timer1 weekdays) | Days of Week (pump clock timer1 weekdays) | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.224` | `pump_clock_timer2_start_time` | Startzeit (pump clock timer2 start time) | Start time (pump clock timer2 start time) | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.225` | `pump_clock_timer2_stop_time` | Stoppzeit (pump clock timer2 stop time) | Stoppzeit (pump clock timer2 stop time) | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.226` | `pump_clock_timer2_weekdays` | Wochentage (pump clock timer2 weekdays) | Days of Week (pump clock timer2 weekdays) | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.227` | `pump_clock_timer3_start_time` | Startzeit (pump clock timer3 start time) | Start time (pump clock timer3 start time) | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.228` | `pump_clock_timer3_stop_time` | Stoppzeit (pump clock timer3 stop time) | Stoppzeit (pump clock timer3 stop time) | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.229` | `pump_clock_timer3_weekdays` | Wochentage (pump clock timer3 weekdays) | Days of Week (pump clock timer3 weekdays) | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.230` | `out1_clock_timer1_start_time` | Startzeit (Ausgang 1) [4.230] | Start time (Output 1) [4.230] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.231` | `out1_clock_timer1_stop_time` | Stoppzeit (Ausgang 1) [4.231] | Stoppzeit (Output 1) [4.231] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.232` | `out1_clock_timer1_weekdays` | Wochentage (Ausgang 1) [4.232] | Days of Week (Output 1) [4.232] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.233` | `out1_clock_timer2_start_time` | Startzeit (Ausgang 1) [4.233] | Start time (Output 1) [4.233] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.234` | `out1_clock_timer2_stop_time` | Stoppzeit (Ausgang 1) [4.234] | Stoppzeit (Output 1) [4.234] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.235` | `out1_clock_timer2_weekdays` | Wochentage (Ausgang 1) [4.235] | Days of Week (Output 1) [4.235] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.236` | `out1_clock_timer3_start_time` | Startzeit (Ausgang 1) [4.236] | Start time (Output 1) [4.236] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.237` | `out1_clock_timer3_stop_time` | Stoppzeit (Ausgang 1) [4.237] | Stoppzeit (Output 1) [4.237] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.238` | `out1_clock_timer3_weekdays` | Wochentage (Ausgang 1) [4.238] | Days of Week (Output 1) [4.238] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.239` | `rssi_from_client` | RSSI Signal (vom Control Module) | RSSI signal strength (from Control Module) | Firmware | sensor |  | -1000 … 1000 | 0 | – | – | ja | beide |
| `4.240` | `rtc_utc_offset_in_s` | Lokale Zeit = UTC + diese Differenz | Local time = UTC + this offset | Firmware | number | s | -86400 … 86400 | 0 | ja | – | ja | beide |
| `4.241` | `out2_clock_timer1_start_time` | Startzeit (Ausgang 2) [4.241] | Start time (Output 2) [4.241] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.242` | `out2_clock_timer1_stop_time` | Stoppzeit (Ausgang 2) [4.242] | Stoppzeit (Output 2) [4.242] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.243` | `out2_clock_timer1_weekdays` | Wochentage (Ausgang 2) [4.243] | Days of Week (Output 2) [4.243] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.244` | `out2_clock_timer2_start_time` | Startzeit (Ausgang 2) [4.244] | Start time (Output 2) [4.244] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.245` | `out2_clock_timer2_stop_time` | Stoppzeit (Ausgang 2) [4.245] | Stoppzeit (Output 2) [4.245] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.246` | `out2_clock_timer2_weekdays` | Wochentage (Ausgang 2) [4.246] | Days of Week (Output 2) [4.246] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.247` | `out2_clock_timer3_start_time` | Startzeit (Ausgang 2) [4.247] | Start time (Output 2) [4.247] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.248` | `out2_clock_timer3_stop_time` | Stoppzeit (Ausgang 2) [4.248] | Stoppzeit (Output 2) [4.248] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.249` | `out2_clock_timer3_weekdays` | Wochentage (Ausgang 2) [4.249] | Days of Week (Output 2) [4.249] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.250` | `out3_clock_timer1_start_time` | Startzeit (Ausgang 3) [4.250] | Start time (Output 3) [4.250] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.251` | `out3_clock_timer1_stop_time` | Stoppzeit (Ausgang 3) [4.251] | Stoppzeit (Output 3) [4.251] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.252` | `out3_clock_timer1_weekdays` | Wochentage (Ausgang 3) [4.252] | Days of Week (Output 3) [4.252] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.253` | `out3_clock_timer2_start_time` | Startzeit (Ausgang 3) [4.253] | Start time (Output 3) [4.253] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.254` | `out3_clock_timer2_stop_time` | Stoppzeit (Ausgang 3) [4.254] | Stoppzeit (Output 3) [4.254] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.255` | `out3_clock_timer2_weekdays` | Wochentage (Ausgang 3) [4.255] | Days of Week (Output 3) [4.255] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.256` | `out3_clock_timer3_start_time` | Startzeit (Ausgang 3) [4.256] | Start time (Output 3) [4.256] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.257` | `out3_clock_timer3_stop_time` | Stoppzeit (Ausgang 3) [4.257] | Stoppzeit (Output 3) [4.257] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.258` | `out3_clock_timer3_weekdays` | Wochentage (Ausgang 3) [4.258] | Days of Week (Output 3) [4.258] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.259` | `out4_clock_timer1_start_time` | Startzeit (Ausgang 4) [4.259] | Start time (Output 4) [4.259] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.260` | `out4_clock_timer1_stop_time` | Stoppzeit (Ausgang 4) [4.260] | Stoppzeit (Output 4) [4.260] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.261` | `out4_clock_timer1_weekdays` | Wochentage (Ausgang 4) [4.261] | Days of Week (Output 4) [4.261] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.262` | `out4_clock_timer2_start_time` | Startzeit (Ausgang 4) [4.262] | Start time (Output 4) [4.262] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.263` | `out4_clock_timer2_stop_time` | Stoppzeit (Ausgang 4) [4.263] | Stoppzeit (Output 4) [4.263] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.264` | `out4_clock_timer2_weekdays` | Wochentage (Ausgang 4) [4.264] | Days of Week (Output 4) [4.264] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.265` | `out4_clock_timer3_start_time` | Startzeit (Ausgang 4) [4.265] | Start time (Output 4) [4.265] | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.266` | `out4_clock_timer3_stop_time` | Stoppzeit (Ausgang 4) [4.266] | Stoppzeit (Output 4) [4.266] | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.267` | `out4_clock_timer3_weekdays` | Wochentage (Ausgang 4) [4.267] | Days of Week (Output 4) [4.267] | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.268` | `out1_clock_timer1_light_program` | Lichtprogramm (Ausgang 1) [4.268] | Lichtprogramm (Output 1) [4.268] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.269` | `out1_clock_timer2_light_program` | Lichtprogramm (Ausgang 1) [4.269] | Lichtprogramm (Output 1) [4.269] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.270` | `out1_clock_timer3_light_program` | Lichtprogramm (Ausgang 1) [4.270] | Lichtprogramm (Output 1) [4.270] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.271` | `out2_clock_timer1_light_program` | Lichtprogramm (Ausgang 2) [4.271] | Lichtprogramm (Output 2) [4.271] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.272` | `out2_clock_timer2_light_program` | Lichtprogramm (Ausgang 2) [4.272] | Lichtprogramm (Output 2) [4.272] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.273` | `out2_clock_timer3_light_program` | Lichtprogramm (Ausgang 2) [4.273] | Lichtprogramm (Output 2) [4.273] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.274` | `out3_clock_timer1_light_program` | Lichtprogramm (Ausgang 3) [4.274] | Lichtprogramm (Output 3) [4.274] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.275` | `out3_clock_timer2_light_program` | Lichtprogramm (Ausgang 3) [4.275] | Lichtprogramm (Output 3) [4.275] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.276` | `out3_clock_timer3_light_program` | Lichtprogramm (Ausgang 3) [4.276] | Lichtprogramm (Output 3) [4.276] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.277` | `out4_clock_timer1_light_program` | Lichtprogramm (Ausgang 4) [4.277] | Lichtprogramm (Output 4) [4.277] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.278` | `out4_clock_timer2_light_program` | Lichtprogramm (Ausgang 4) [4.278] | Lichtprogramm (Output 4) [4.278] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.279` | `out4_clock_timer3_light_program` | Lichtprogramm (Ausgang 4) [4.279] | Lichtprogramm (Output 4) [4.279] | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.280` | `out1_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 1) | EIN Dauer für Programm-Reset (Output 1) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.281` | `out1_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 1) | AUS Dauer für Programm-Reset (Output 1) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.282` | `out1_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 1) | EIN Dauer für Programmwechsel (Output 1) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.283` | `out1_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 1) | AUS Dauer für Programmwechsel (Output 1) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.284` | `out2_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 2) | EIN Dauer für Programm-Reset (Output 2) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.285` | `out2_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 2) | AUS Dauer für Programm-Reset (Output 2) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.286` | `out2_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 2) | EIN Dauer für Programmwechsel (Output 2) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.287` | `out2_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 2) | AUS Dauer für Programmwechsel (Output 2) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.288` | `out3_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 3) | EIN Dauer für Programm-Reset (Output 3) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.289` | `out3_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 3) | AUS Dauer für Programm-Reset (Output 3) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.290` | `out3_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 3) | EIN Dauer für Programmwechsel (Output 3) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.291` | `out3_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 3) | AUS Dauer für Programmwechsel (Output 3) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.292` | `out4_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 4) | EIN Dauer für Programm-Reset (Output 4) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.293` | `out4_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 4) | AUS Dauer für Programm-Reset (Output 4) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.294` | `out4_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 4) | EIN Dauer für Programmwechsel (Output 4) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.295` | `out4_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 4) | AUS Dauer für Programmwechsel (Output 4) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.296` | `heating_hysteresis` | Zulässige Abweichung (Hysterese) (heating hysteresis) | Zulässige Abweichung (Hysterese) (heating hysteresis) | Firmware | number | °C | 0.1 … 2.0 | 0.5 | ja | – | ja | beide |
| `4.297` | `frost_protection_temp` | Frotschutz bei Wassertemperatur unter | Frotschutz bei Wassertemperatur unter | Firmware | number | °C | 0.0 … 10.0 | 2.0 | ja | – | ja | beide |
| `4.298` | `frost_protection_hysteresis` | Zulässige Abweichung (Hysterese) (frost protection hysteresis) | Zulässige Abweichung (Hysterese) (frost protection hysteresis) | Firmware | number | °C | 0.1 … 2.0 | 0.5 | ja | – | ja | beide |
| `4.299` | `frost_protection_min_runtime` | Mindest-Laufzeit im Frostschutzbetrieb | Mindest-Laufzeit im Frostschutzbetrieb | Firmware | number | min | 0 … 720 | 15 | ja | – | ja | beide |
| `4.300` | `pump_smart_start_time` | Start-Uhrzeit im Smart Mode | Start-Uhrzeit im Smart Mode | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.301` | `pump_smart_runtime_t_30` | Tägliche Pumpenlaufzeit bei 30°C [hh:mm] | Tägliche Pumpenlaufzeit bei 30°C [hh:mm] | Firmware | number |  | 0 … 86400 | 54000 | ja | – | ja | beide |
| `4.302` | `pump_smart_runtime_t_12` | Tägliche Pumpenlaufzeit bei 12°C [hh:mm] | Tägliche Pumpenlaufzeit bei 12°C [hh:mm] | Firmware | number |  | 0 … 86400 | 21600 | ja | – | ja | beide |
| `4.303` | `pump_winter_runtime` | Tägliche Laufzeit im Winter Mode (<12°C) [hh:mm] | Tägliche Laufzeit im Winter Mode (<12°C) [hh:mm] | Firmware | number |  | 0 … 86400 | 10800 | ja | – | ja | beide |
| `4.304` | `fm_signal_strength` | Signalstärke (muss min. 50% betragen) | Signal strength (must be at least 50%) | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.305` | `out1_manual_light_program` | Teste Lichtprogramm (Ausgang 1) | Teste Lichtprogramm (Output 1) | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.306` | `out2_manual_light_program` | Teste Lichtprogramm (Ausgang 2) | Teste Lichtprogramm (Output 2) | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.307` | `out3_manual_light_program` | Teste Lichtprogramm (Ausgang 3) | Teste Lichtprogramm (Output 3) | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.308` | `out4_manual_light_program` | Teste Lichtprogramm (Ausgang 4) | Teste Lichtprogramm (Output 4) | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.309` | `heating_clock_timer1_start_time` | Beginn der Blockierung (heating clock timer1 start time) | Beginn der Blockierung (heating clock timer1 start time) | Firmware | number |  | 0 … 86400 | 0 | ja | – | ja | beide |
| `4.310` | `heating_clock_timer1_stop_time` | Ende der Blockierung (heating clock timer1 stop time) | Ende der Blockierung (heating clock timer1 stop time) | Firmware | number |  | 0 … 86400 | 32400 | ja | – | ja | beide |
| `4.311` | `heating_clock_timer1_weekdays` | Wochentage (heating clock timer1 weekdays) | Days of Week (heating clock timer1 weekdays) | Firmware | number |  | 0 … 127 | 127 | ja | – | ja | beide |
| `4.312` | `heating_clock_timer2_start_time` | Beginn der Blockierung (heating clock timer2 start time) | Beginn der Blockierung (heating clock timer2 start time) | Firmware | number |  | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.313` | `heating_clock_timer2_stop_time` | Ende der Blockierung (heating clock timer2 stop time) | Ende der Blockierung (heating clock timer2 stop time) | Firmware | number |  | 0 … 86400 | 50400 | ja | – | ja | beide |
| `4.314` | `heating_clock_timer2_weekdays` | Wochentage (heating clock timer2 weekdays) | Days of Week (heating clock timer2 weekdays) | Firmware | number |  | 0 … 127 | 127 | ja | – | ja | beide |
| `4.315` | `heating_clock_timer3_start_time` | Beginn der Blockierung (heating clock timer3 start time) | Beginn der Blockierung (heating clock timer3 start time) | Firmware | number |  | 0 … 86400 | 64800 | ja | – | ja | beide |
| `4.316` | `heating_clock_timer3_stop_time` | Ende der Blockierung (heating clock timer3 stop time) | Ende der Blockierung (heating clock timer3 stop time) | Firmware | number |  | 0 … 86400 | 86400 | ja | – | ja | beide |
| `4.317` | `heating_clock_timer3_weekdays` | Wochentage (heating clock timer3 weekdays) | Days of Week (heating clock timer3 weekdays) | Firmware | number |  | 0 … 127 | 127 | ja | – | ja | beide |
| `4.318` | `ram_pump_smart_runtime_in_s` | Ram pump smart runtime in s | Ram pump smart runtime in s | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | beide |
| `4.319` | `pump_smart_date_code` | Pump smart date code | Pump smart date code | Firmware | number |  | 0 … 999999 | 0 | ja | – | ja | beide |
| `4.320` | `pump_smart_planned_runtime` | Geplante Laufzeit heute (Smart Mode) | Planned runtime today (Smart mode) | Firmware | sensor |  | 0 … 86400 | 0 | – | – | – | unbestimmt |
| `4.321` | `pump_smart_expired_runtime` | Bisherige Laufzeit heute | Actual runtime today | Firmware | sensor |  | 0 … 86400 | 0 | – | – | ja | beide |
| `4.322` | `pump_smart_t_average` | Durchschnittliche Wassertemperatur | Average temperature | Firmware | sensor | °C | -10.0 … 50.0 | 0.0 | – | – | ja | beide |
| `4.323` | `rtc_cal_offset_s_per_24h` | Korrektur der Uhrzeit in 24 Stunden | Korrektur der Uhrzeit in 24 Stunden | Firmware | number | s | -42.0 … 42.0 | 0.0 | ja | – | ja | beide |
| `4.324` | `se_off_on_total` | Salzelektrolyse AUS > EIN-Zyklen (insgesamt) | Salt electrolysis OFF > ON cycles (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.325` | `se_off_on_today` | Salzelektrolyse AUS > EIN-Zyklen (heute) | Salt electrolysis OFF > ON cycles (today) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.326` | `se_polarity_changes_total` | Polaritätswechsel (insgesamt) | Salt electrolysis polarity reversals (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.327` | `se_polarity_changes_today` | Polaritätswechsel (heute) | Salt electrolysis polarity reversals (today) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.328` | `se_refresh_cycles_total` | Salzelektrolyse Refresh-Zyklen (insgesamt) | Salt electrolysis refresh cycles (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.329` | `se_refresh_cycles_today` | Salzelektrolyse Refresh-Zyklen (heute) | Salt electrolysis refresh cycles (today) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.330` | `se_refresh_cycles_failed_total` | Fehlgeschlagene Refresh-Zyklen (insgesamt) | Salt electrolysis failed refresh cycles (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.331` | `se_refresh_on_time_in_ms` | Zyklus-Einschaltdauer | Cycle ON time | Firmware | number | ms | 10 … 10000 | 20 | ja | – | ja | salt |
| `4.332` | `se_refresh_off_time_in_ms` | Zyklus-Ausschaltdauer | Cycle OFF time | Firmware | number | ms | 10 … 10000 | 20 | ja | – | ja | salt |
| `4.333` | `se_refresh_cycles` | Anzahl der Zyklen | No. of cycles | Firmware | number |  | 1 … 10 | 3 | ja | – | ja | salt |
| `4.334` | `se_refresh_target_state` | Sollzustand (0=AUS / 1=EIN) | Target state ( 0=OFF / 1=ON ) | Firmware | number |  | 0 … 1 | 0 | ja | – | ja | salt |
| `4.335` | `ram_cl_dos_time_today_in_s` | Chlordosierszeit heute | Chlorine dosing time today | Firmware | sensor | s | 0 … 999999 | 0 | – | – | ja | cl-ph |
| `4.336` | `cl_max_daily_dos_in_l_dec1` | Max. Chlordosierung pro Tag | Max. chlorine dosing per day | Firmware | number | l | 0.0 … 99.9 | 8.0 | ja | – | ja | cl-ph |
| `4.337` | `cl_max_daily_dos_in_l_per_m3_dec2` | Max. Chlordosierung pro Tag (l/m³) | Max. chlorine dosing per day (l/m³) | Firmware | sensor | l/m³ | 0.0 … 9999.99 | 0.02 | – | – | ja | cl-ph |
| `4.338` | `cl_max_daily_dos_in_mg_per_l_dec2` | Max. Chlordosierung pro Tag (aktives Chlor) | Max. chlorine dosing per day (active chlorine) | Firmware | sensor | mg/l | 0.0 … 9999.99 | 0.28 | – | – | ja | cl-ph |
| `4.339` | `cl_dos_today_in_l_dec1` | Chlordosiermenge heute | Chlorine dosing amount today | Firmware | sensor | l | 0.0 … 99999.9 | 0.0 | – | – | ja | cl-ph |
| `4.340` | `ram_ph_dos_time_today_in_s` | pH-Dosierzeit heute | pH dosing time today | Firmware | sensor | s | 0 … 999999 | 0 | – | – | ja | beide |
| `4.341` | `ph_max_daily_dos_in_l_dec1` | Max. pH-Dosierung pro Tag | Max. pH dosing per day | Firmware | number | l | 0.0 … 99.9 | 4.0 | ja | – | ja | beide |
| `4.342` | `ph_max_daily_dos_in_l_per_m3_dec2` | Max. pH-Dosierung pro Tag (l/m³) | Max. pH dosing per day (l/m³) | Firmware | sensor | l/m³ | 0.0 … 9999.99 | 0.01 | – | – | ja | beide |
| `4.343` | `ph_dos_today_in_l_dec1` | pH-Dosiermenge heute | pH dosing amount today | Firmware | sensor | l | 0.0 … 99999.9 | 0.0 | – | – | ja | beide |
| `4.344` | `mv_out_of_range_lower_limit` | Messbereichsfehler: Untergrenze (mv out of range lower limit) | Out of range error: Lower limit (mv out of range lower limit) | Firmware | number | mV | 0 … 500 | 100 | ja | – | ja | beide |
| `4.345` | `mv_out_of_range_delay_in_s` | Messbereichsfehler: Verzögerungszeit (mv out of range delay in s) | Out of range error: Delay time (mv out of range delay in s) | Firmware | number | s | 0 … 300 | 60 | ja | – | ja | beide |
| `4.346` | `ph_out_of_range_lower_limit_dec1` | Messbereichsfehler: Untergrenze (ph out of range lower limit dec1) | Out of range error: Lower limit (ph out of range lower limit dec1) | Firmware | number | pH | 0.0 … 6.0 | 5.0 | ja | – | ja | beide |
| `4.347` | `ph_out_of_range_upper_limit_dec1` | Messbereichsfehler: Obergrenze | Out of range error: Upper limit | Firmware | number | pH | 8.0 … 9.9 | 9.0 | ja | – | ja | beide |
| `4.348` | `ph_out_of_range_delay_in_s` | Messbereichsfehler: Verzögerungszeit (ph out of range delay in s) | Out of range error: Delay time (ph out of range delay in s) | Firmware | number | s | 0 … 300 | 60 | ja | – | ja | beide |
| `4.349` | `se_polarity_cycle_test` | Accelerated polarity change for testing after | Accelerated polarity change for testing after | Firmware | number | min | 0 … 480 | 0 | ja | – | ja | salt |
| `4.350` | `se_refresh_retries` | Wiederholungsversuche für Refresh-Zyklen | Number of retries for refresh cycles | Firmware | number |  | 1 … 10 | 3 | ja | – | ja | salt |
| `4.351` | `se_relay_fault_detection_delay_in_s` | Verzögerung vor Fehlererkennung | Delay before fault detection | Firmware | number | s | 10 … 120 | 10 | ja | – | ja | salt |
| `4.352` | `se_verify_delay_after_switching_in_s` | Verifizierungsverzögerung nach Relaisumschaltung | Verification delay after relay switching | Firmware | number | s | 1 … 10 | 3 | ja | – | ja | salt |
| `4.353` | `se_verify_delay_after_refresh_in_s` | Verifizierungsverzögerung nach Refresh-Zyklen | Verification delay after refresh cycles | Firmware | number | s | 1 … 60 | 5 | ja | – | ja | salt |
| `5.2` | `language` | Menüsprache | Menu language | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.3` | `ph_dos_amount` | pH Dosiermenge anpassen | Adjust pH dosing amount | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.4` | `ph_increase_dosing` | Dosiermenge erhöhen | Increase dos. amount | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.5` | `se_production_level` | Produktionsleistung anpassen | Adjust salt electrolysis production level | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.6` | `se_increase_production` | Produktionsleistung erhöhen | Increase salt electrolysis production level | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.7` | `default_set` | Regionale Standard-Einstellungen für | Regionale Standard-Einstellungen für | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.8` | `ph_dos_dir` | Produkt für pH-Dosierung | Product used for pH dosing | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.9` | `alarm_sound` | Signalton bei Meldungen | Acoustic alarm signal in case of messages | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.10` | `controller_type` | Gerätetyp (temporär für Demo) | Controller type (temporary for demo) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.11` | `use_flow_in_bnc` | Paddelschalter am Eingang FLOW (BNC) | Paddle switch on FLOW input (BNC) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.12` | `level_ph_in` | Niveau-Überwachung pH | Level switch in the pH canister | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.13` | `level_mv_in` | Niveau-Überwachung Chlor | Level switch in the Cl canister | Firmware | sensor |  |  |  | ja | – | ja | cl-ph |
| `5.14` | `welcome_y_n` | Erstinbetriebnahme beim nächsten Start (welcome y n) | Erstinbetriebnahme beim nächsten Start (welcome y n) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.15` | `redox_adjusted` | Redox-Sollwert eingestellt? | Redox setpoint adjusted? | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.16` | `demo_mode` | Messwert-Simulation | Simulate measurement readings | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.17` | `se_polarity` | Polarität (se polarity) | Polarity | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.18` | `add_cl_method` | Add cl method | Add cl method | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.19` | `sw_loading_type` | Software-Update Variante | Select Software update option | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.20` | `opmode` | Automatik-Betrieb | Automatic operation | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.21` | `se_manual_continuous` | Dauer-Betrieb | Continuous operation | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.22` | `ph_status` | pH-Status | pH status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.23` | `ph_status_display` | pH status display | pH status display | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.24` | `ph_dos_dir_24` | Dosierung (ph dos dir 24) | Current pH dosing direction | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.25` | `se_status` | mV-Status (SE) | mV status (SE) | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.26` | `mv_status_display` | Redox status display | Redox status display | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.27` | `system_status` | System-Status | System state | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.28` | `flow_in_230` | 230V~ Signal von der Filterpumpe | 230V~ signal from the filter pump | Firmware | sensor |  |  |  | – | – | – | unbestimmt |
| `5.29` | `flow_pump_status` | Flow pump status | Flow pump status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.30` | `level_ph_in_30` | Niveau-Eingang pH (BNC) | Level input pH (BNC) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.31` | `level_mv_in_31` | Niveau-Eingang Chlor (BNC) | Level input chlorine (BNC) | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.32` | `salt_status` | Salz-Status | Salt status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.33` | `t_status` | Temp.-Status | Temp. status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.34` | `se_mode` | Polarität (se mode) | Salt electrolysis polarity mode | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.35` | `se_cell_type` | Angeschlossener Zellen-Typ (se cell type) | Identified connected cell type | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.36` | `pool_cover_contact` | Rollladen-Kontakt (BNC) | Pool cover contact (BNC) | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.37` | `gas_sensor` | Gas-Sensor | Gas sensor | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.38` | `se_on_off` | SE Status | Salt electrolysis on/off state | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.39` | `mv_dos_dir` | Dosierrichtung mV | Dosing direction mV | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.40` | `se_on_off_40` | Salzelektrolyse EIN/AUS | Salt electrolysis ON/OFF | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.41` | `se_opmode` | Salzelektrolyse Betriebsart | Salt electrolysis operating mode | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.42` | `ph_on_off` | Automatische pH-Dosierung EIN/AUS | Automatic pH dosing ON/OFF | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.43` | `se_cell_type_43` | Angeschlossener Zellen-Typ (se cell type 43) | Connected cell type | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.44` | `se_polarity_44` | Polarität (se polarity 44) | Current polarity | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.45` | `ph_status_info` | Ph status info | Ph status info | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.46` | `se_status_info` | Se status info | Se status info | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.47` | `sys_status` | Sys status | Sys status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.48` | `sys_status_info` | Sys status info | Sys status info | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.49` | `se_auto_plus_days` | Wochentag für plus+ Zyklus | Day of week for the weekly plus+ cycle | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.50` | `se_stop_if_temp_low` | Elektrolyse stoppen bei geringer Temperatur | Stop salt electrolysis if temperature low | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.51` | `se_stop_if_salt_low` | Elektrolyse stoppen bei wenig Salz | Stop electrolysis if salt level low | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.52` | `show_circulation` | Filterpumpe ein/aus anzeigen | Show filtration on/off | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.53` | `show_alarms` | Alarm anzeigen | Alarm anzeigen | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.54` | `show_calibrations` | Kalibrierungen anzeigen | Display calibrations | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.55` | `show_settings` | Benutzereingaben anzeigen (Einstellungen) | Benutzereingaben anzeigen (Einstellungen) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.56` | `show_others` | Sonstige Events anzeigen | Sonstige Events anzeigen | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.57` | `simulate_message` | Simuliere Safe Mode / Stop Meldungen | Simuliere Safe Mode / Stop Meldungen | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.58` | `run_ph_pump` | pH-Pumpe für eine Minute einschalten | pH-Pumpe für eine Minute einschalten | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.59` | `ph_pause_runtime` | pH-Dosierung pausieren für | Pause pH dosing for | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.60` | `se_pause_runtime` | Salzelektrolyse pausieren für | Pause salt electrolysis for | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.61` | `also_pause_ph` | pH-Dosierung ebenfalls pausieren | pH-Dosierung ebenfalls pausieren | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.62` | `also_pause_se` | Salzelektrolyse ebenfalls pausieren | Salzelektrolyse ebenfalls pausieren | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.63` | `se_boost_runtime` | Dauer des BOOST Modes | Duration of BOOST mode | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.64` | `toggle_guest_guest` | Umschalten Gast → Gast | Switch Guest → Guest | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.65` | `toggle_guest_service` | Umschalten Gast → Service | Switch Guest → Service | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.66` | `guest_guest_66` | Gast → Gast (guest guest 66) | Guest → Guest (guest guest 66) | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.67` | `guest_user_67` | Gast → Benutzer (guest user 67) | Guest → User (guest user 67) | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.68` | `user_user_68` | Benutzer → Benutzer | User → User | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.69` | `user_service_69` | Benutzer → Service | User → Service | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.70` | `customer_iel_70` | Zugriffsebene Kunde und IEL (customer iel 70) | Access level customer and IEL (customer iel 70) | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.71` | `guest_71` | Guest (guest 71) | Guest (guest 71) | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.72` | `user_72` | User (user 72) | User (user 72) | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.73` | `ph_value_status` | Ph value status | Ph value status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.74` | `se_value_status` | Se value status | Se value status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.75` | `t_value_status` | T value status | T value status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.76` | `salt_value_status` | Salt value status | Salt value status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.77` | `standby_info` | Standby info | Standby info | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.78` | `ph_opmode_icon` | pH opmode icon | pH opmode icon | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.79` | `ph_pump_status` | Ph pump status | Ph pump status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.80` | `ph_minus_canister_status` | pH-Minus Kanister | pH-Minus canister | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.81` | `se_opmode_81` | Salt electrolysis operating mode (auto/constant/boost/pause) | Salt electrolysis operating mode (auto/constant/boost/pause) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.82` | `se_polarity_status` | Se polarity status | Se polarity status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.83` | `cover_status` | Cover status | Cover status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.84` | `t_low_status` | T low status | T low status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.85` | `se_const` | Se const | Se const | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.86` | `run_init` | Erstinbetriebnahme beim nächsten Start (run init) | Erstinbetriebnahme beim nächsten Start (run init) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.87` | `run_endtest_manual` | Endtest (manuell) beim Systemstart | Endtest (manuell) beim Systemstart | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.88` | `run_endtest_auto` | Endtest (Auto) beim Systemstart | Endtest (Auto) beim Systemstart | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.89` | `run_se` | Salzelektrolyse einschalten | Switch on salt electrolysis | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.90` | `context_menu_login` | Login für Kontext-Menüs | Login für Kontext-Menüs | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.91` | `auto_login` | Auto-Login aktivieren | Auto-Login aktivieren | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.92` | `sys_overview` | System-Übersicht | System-Übersicht | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.93` | `cover_switch` | Rollladenschalter | Pool cover switch | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.94` | `se_safety` | Bei Erkennung eines Redox-Problems (se safety) | If a redox problem is detected (se safety) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.95` | `ph_safety` | Bei Erkennung eines Problems | If a pH problem is detected | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.96` | `mv_setpoint_max_time` | Überwachung Redox-Sollwert | Überwachung Redox-Sollwert | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.97` | `mv_reaction_max_time` | Überwachung Redox-Reaktion | Überwachung Redox-Reaktion | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.98` | `flow_contact` | Eingang Flow / Paddelschalter (BNC) | Flow / paddle switch input (BNC) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.99` | `salt_use_add_salt_wizard` | "Assisten für Salzzugabe" aktivieren | Activate 'Add salt' wizard | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.100` | `se_plus_cycles_per_week` | Täglich oder wöchentlich | Daily or weekly plus+ cycles | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.101` | `se_plus_x7` | Tägliche plus+ Zyklen | Additional plus+ cycles every day | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.102` | `ph_run_suction` | pH-Pumpe einschalten (zeitbegrenzt) | pH-Pumpe einschalten (zeitbegrenzt) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.103` | `ph_cal_method` | Beckenmessung oder Pufferlösung? | Beckenmessung oder Pufferlösung? | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.104` | `se_activate_boost_gui` | BOOST Mode starten (se activate boost gui) | Activate BOOST mode (se activate boost gui) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.105` | `se_activate_manual_gui` | Zeitbegrenzten Produktionszyklus starten (se activate manual gui) | Activate time-limited constant production (se activate manual gui) | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.106` | `se_activate_pause_gui` | Salzelektrolyse pausieren (se activate pause gui) | Pause salt electrolysis (se activate pause gui) | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.107` | `auto_login_level` | Auto-Login Benutzerrechte | Auto-Login Benutzerrechte | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.108` | `ph_activate_manual_gui` | Zeitbegrenzte pH-Dosierung starten (ph activate manual gui) | Zeitbegrenzte pH-Dosierung starten (ph activate manual gui) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.109` | `ph_activate_pause_gui` | pH-Dosierung pausieren (ph activate pause gui) | pH-Dosierung pausieren (ph activate pause gui) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.110` | `ph_manual_stop_at_setpoint` | Dosierung stoppen am Sollwert | Dosierung stoppen am Sollwert | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.111` | `se_manual_stop_at_setpoint` | Produktion stoppen, wenn Sollwert erreicht | Stop production when setpoint is reached | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.112` | `se_never_stop_plus` | plus+ Zyklen nicht stoppen (nicht empfohlen) | Never stop plus+ cycles (not recommended) | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.113` | `se_safety_without_continue` | Bei Erkennung eines Redox-Problems (se safety without continue) | If a redox problem is detected (se safety without continue) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.114` | `cl_correct` | Korrekten Chlorwert im Becken bestätigen | Confirm correct chlorine level in the pool | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.115` | `auto_summer_winter_time` | Automatischer Wechsel Sommer-/Winterzeit | Automatic summer/winter time changeover | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.116` | `salt_pre_warning` | Vorwarnung bei sinkendem Salzgehalt | Show info message, when salt level drops | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.117` | `run_se_in_overview` | SE Zyklus | SE cycle | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.118` | `ph_pump_on_off` | <<< pH-Pumpe | pH pump on/off state | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.119` | `gui_run_init` | Gui run init | Gui run init | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.120` | `se_test_running` | Se test running | Se test running | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.121` | `enable_endtest_auto` | Enable endtest auto | Enable endtest auto | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.122` | `se_blocked` | SE blocked | SE blocked | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.123` | `plus_cycle_active` | Plus+ cycle active | Plus+ cycle active | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.124` | `safe_mode_cycle_active` | Safe mode production cycle active | Safe mode production cycle active | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.125` | `se_opmode_icon` | Se opmode icon | Se opmode icon | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.126` | `se_safe_mode` | Salt electrolysis Safe Mode active (after redox problem) | Salt electrolysis Safe Mode active (after redox problem) | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.127` | `se_safe_mode_cycle_active` | Safe Mode production cycle currently running | Safe Mode production cycle currently running | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.128` | `ph_opmode` | pH dosing operating mode (auto/manual/pause/off) | pH dosing operating mode (auto/manual/pause/off) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.129` | `gui_no_pin_code` | Gui no pin code | Gui no pin code | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.130` | `se_activate_boost` | Se activate boost | Se activate boost | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.131` | `se_activate_manual` | Se activate manual | Se activate manual | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.132` | `se_activate_pause` | Se activate pause | Se activate pause | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.133` | `ph_activate_manual` | pH activate manual | pH activate manual | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.134` | `ph_activate_pause` | pH activate pause | pH activate pause | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.135` | `se_activate_boost_gui_2` | BOOST Mode starten (se activate boost gui 2) | Activate BOOST mode (se activate boost gui 2) | Firmware | sensor |  |  |  | ja | – | ja | salt |
| `5.136` | `se_deactivate_manual` | Zeitbegrenzten Produktionszyklus starten (se deactivate manual) | Activate time-limited constant production (se deactivate manual) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.137` | `se_deactivate_pause` | Salzelektrolyse pausieren (se deactivate pause) | Pause salt electrolysis (se deactivate pause) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.138` | `ph_deactivate_manual` | Zeitbegrenzte pH-Dosierung starten (ph deactivate manual) | Zeitbegrenzte pH-Dosierung starten (ph deactivate manual) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.139` | `ph_deactivate_pause` | pH-Dosierung pausieren (ph deactivate pause) | pH-Dosierung pausieren (ph deactivate pause) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.140` | `accelerated_test` | Verkürzte Zeiten zum Testen | Verkürzte Zeiten zum Testen | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.141` | `ph_blocked_by_salt` | Ph blocked by salt | Ph blocked by salt | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.142` | `ph_blocked` | pH blocked | pH blocked | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.143` | `ph_plus_canister_status` | pH-Plus Kanister | pH-Plus canister | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.144` | `se_rx_mon_status` | Redox monitoring status of the salt electrolysis | Redox monitoring status of the salt electrolysis | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.145` | `adc1_delta_old_new_set` | ADC 1 Differenz alt/neu gesetzt | ADC 1 old/new delta set | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.146` | `is_summertime` | Sommerzeit aktiv | Daylight saving time active | abgeleitet | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.147` | `hw_version` | Hardware version | Hardware version | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.148` | `activate_logging` | Data Logging auf USB Stick aktivieren | Data Logging auf USB Stick aktivieren | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.149` | `start_in_expert_mode` | Experten-Modus beim Systemstart | Experten-Modus beim Systemstart | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.150` | `wifi` | WLAN (WiFi) aktivieren | Activate WiFi | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.151` | `dhcp` | DHCP (automatische Konfiguration) | DHCP (automatische Konfiguration) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.152` | `wifi_state` | WLAN (WiFi) Status | WiFi status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.153` | `wifi_signal` | WLAN (WiFi) Signalstärke | WiFi signal strength | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.154` | `mv_on_off` | Automatische Chlor-Dosierung EIN/AUS | Automatic chlorine dosing ON/OFF | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.155` | `mv_activate_manual_gui` | Zeitbegrenzte Chlor-Dosierung starten (mv activate manual gui) | Zeitbegrenzte Chlor-Dosierung starten (mv activate manual gui) | Firmware | sensor |  |  |  | ja | – | ja | cl-ph |
| `5.156` | `mv_deactivate_manual` | Zeitbegrenzte Chlor-Dosierung starten (mv deactivate manual) | Zeitbegrenzte Chlor-Dosierung starten (mv deactivate manual) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.157` | `mv_activate_pause_gui` | Chlor-Dosierung pausieren (mv activate pause gui) | Chlor-Dosierung pausieren (mv activate pause gui) | Firmware | sensor |  |  |  | ja | – | ja | cl-ph |
| `5.158` | `mv_deactivate_pause` | Chlor-Dosierung pausieren (mv deactivate pause) | Chlor-Dosierung pausieren (mv deactivate pause) | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.159` | `mv_run_suction` | Chlor-Pumpe einschalten (zeitbegrenzt) | Chlor-Pumpe einschalten (zeitbegrenzt) | Firmware | sensor |  |  |  | ja | – | ja | cl-ph |
| `5.160` | `mv_pause_runtime` | Chlor-Dosierung pausieren für | Pause chlorine dosing for | Firmware | select |  |  |  | ja | – | ja | cl-ph |
| `5.161` | `also_pause_mv` | Chlor-Dosierung ebenfalls pausieren | Chlor-Dosierung ebenfalls pausieren | Firmware | sensor |  |  |  | ja | – | ja | cl-ph |
| `5.162` | `mv_activate_manual` | Redox activate manual | Redox activate manual | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.163` | `mv_activate_pause` | Redox activate pause | Redox activate pause | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.164` | `run_mv_pump` | Chlorpumpe für eine Minute einschalten | Chlorpumpe für eine Minute einschalten | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.165` | `mv_pump_on_off` | Cl-Pumpe >>> | Chlorine pump on/off state | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.166` | `mv_opmode` | Chlorine dosing operating mode (auto/manual/pause/off) | Chlorine dosing operating mode (auto/manual/pause/off) | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.167` | `mv_status` | mV-Status | mV status | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.168` | `mv_pump_status` | Mv pump status | Mv pump status | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.169` | `mv_canister_status` | Chlor Kanister | Chlorine canister | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.170` | `mv_value_status` | Mv value status | Mv value status | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.171` | `mv_status_info` | Mv status info | Mv status info | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.172` | `device_type` | Gerätetyp (device type) | Gerätetyp | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.173` | `device_type_173` | Gerätetyp (device type 173) | Device type | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.174` | `webportal_state` | Webportal Status | Web portal status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.175` | `mv_dos_amount` | Chlor Dosiermenge anpassen | Adjust chlorine dosing amount | Firmware | select |  |  |  | ja | – | ja | cl-ph |
| `5.176` | `temp_sensor` | Temperatur-Sensor | Temperature sensor | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.177` | `mv_opmode_icon` | Redox opmode icon | Redox opmode icon | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.178` | `detected_device_type` | Erkannter Gerätetyp | Detected device type | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.179` | `mv_blocked` | Redox blocked | Redox blocked | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.180` | `last_detected_device_type` | Zuletzt erkannter Gerätetyp | Zuletzt erkannter Gerätetyp | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.181` | `resend_all_topics` | Alle Themen erneut senden | Resend all topics | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.182` | `use_flow_in_230v` | 230V~ Signal von der Filterpumpe verwenden | 230V~ Signal von der Filterpumpe verwenden | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.183` | `device_6_l_per_h` | Geät hat 6l/h Pumpen | Device has 6l/h pumps | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.184` | `vsp_opmode` | Betriebsart Filterpumpe (vsp opmode) | Filtration mode | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.185` | `heating_opmode` | Betriebsart Heizung (auto\|aus) | Heating mode (auto/off) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.186` | `out1_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 1) | Operating mode (auto/on/off) (Output 1) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.187` | `out2_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 2) | Operating mode (auto/on/off) (Output 2) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.188` | `out3_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 3) | Operating mode (auto/on/off) (Output 3) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.189` | `out4_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 4) | Operating mode (auto/on/off) (Output 4) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.190` | `vsp_used` | Vsp used | Vsp used | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.191` | `heating_used` | Heating used | Heating used | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.192` | `out1_used` | Out1 used | Out1 used | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.193` | `out2_used` | Out2 used | Out2 used | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.194` | `out3_used` | Out3 used | Out3 used | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.195` | `out4_used` | Out4 used | Out4 used | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.196` | `vsp_speed` | Vsp speed | Vsp speed | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.197` | `vsp_on_off` | Vsp on off | Vsp on off | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.198` | `heating_on_off` | Heating on off | Heating on off | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.199` | `out1_on_off` | Out1 on off | Out1 on off | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.200` | `out2_on_off` | Out2 on off | Out2 on off | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.201` | `out3_on_off` | Out3 on off | Out3 on off | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.202` | `out4_on_off` | Out4 on off | Out4 on off | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.203` | `fm_connection_status` | Verbindungsstaus (fm connection status) | Control Module connection status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.204` | `water_treatment_status` | Wasser- pflege | Water treatment | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.205` | `fm_connect_mode` | Smart&Easy Control Module verbinden | Connect Smart&Easy Control Module | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.206` | `pump_clock_timer1_active` | Zeitschaltuhr aktiv (pump clock timer1 active) | Clock timer active (pump clock timer1 active) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.207` | `pump_clock_timer1_speed` | Pumpengeschwindigkeit (pump clock timer1 speed) | Pumpengeschwindigkeit (pump clock timer1 speed) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.208` | `pump_clock_timer2_active` | Zeitschaltuhr aktiv (pump clock timer2 active) | Clock timer active (pump clock timer2 active) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.209` | `pump_clock_timer2_speed` | Pumpengeschwindigkeit (pump clock timer2 speed) | Pumpengeschwindigkeit (pump clock timer2 speed) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.210` | `pump_clock_timer3_active` | Zeitschaltuhr aktiv (pump clock timer3 active) | Clock timer active (pump clock timer3 active) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.211` | `pump_clock_timer3_speed` | Pumpengeschwindigkeit (pump clock timer3 speed) | Pumpengeschwindigkeit (pump clock timer3 speed) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.212` | `out1_clock_timer1_active` | Zeitschaltuhr aktiv (Ausgang 1) [5.212] | Clock timer active (Output 1) [5.212] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.213` | `out1_clock_timer2_active` | Zeitschaltuhr aktiv (Ausgang 1) [5.213] | Clock timer active (Output 1) [5.213] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.214` | `out1_clock_timer3_active` | Zeitschaltuhr aktiv (Ausgang 1) [5.214] | Clock timer active (Output 1) [5.214] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.215` | `use_vsp` | Verwende variable Filterpumpe | Use variable speed pump | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.216` | `vsp_extend_runtime_to_t_div_2` | Laufzeitverlängerung bei hohen Temp. | Laufzeitverlängerung bei hohen Temp. | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.217` | `out1_function` | Funktion OUT 1 (Ausgang 1) [5.217] | Funktion OUT 1 (Output 1) [5.217] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.218` | `out2_function` | Funktion OUT 2 (Ausgang 2) [5.218] | Funktion OUT 2 (Output 2) [5.218] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.219` | `out3_function` | Funktion OUT 3 (Ausgang 3) [5.219] | Funktion OUT 3 (Output 3) [5.219] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.220` | `out4_function` | Funktion OUT 4 (Ausgang 4) [5.220] | Funktion OUT 4 (Output 4) [5.220] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.221` | `rtc_utc_offset_valid` | UTC-Versatz der Uhr gültig | Clock UTC offset valid | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.222` | `out2_clock_timer1_active` | Zeitschaltuhr aktiv (Ausgang 2) [5.222] | Clock timer active (Output 2) [5.222] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.223` | `out2_clock_timer2_active` | Zeitschaltuhr aktiv (Ausgang 2) [5.223] | Clock timer active (Output 2) [5.223] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.224` | `out2_clock_timer3_active` | Zeitschaltuhr aktiv (Ausgang 2) [5.224] | Clock timer active (Output 2) [5.224] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.225` | `out3_clock_timer1_active` | Zeitschaltuhr aktiv (Ausgang 3) [5.225] | Clock timer active (Output 3) [5.225] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.226` | `out3_clock_timer2_active` | Zeitschaltuhr aktiv (Ausgang 3) [5.226] | Clock timer active (Output 3) [5.226] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.227` | `out3_clock_timer3_active` | Zeitschaltuhr aktiv (Ausgang 3) [5.227] | Clock timer active (Output 3) [5.227] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.228` | `out4_clock_timer1_active` | Zeitschaltuhr aktiv (Ausgang 4) [5.228] | Clock timer active (Output 4) [5.228] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.229` | `out4_clock_timer2_active` | Zeitschaltuhr aktiv (Ausgang 4) [5.229] | Clock timer active (Output 4) [5.229] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.230` | `out4_clock_timer3_active` | Zeitschaltuhr aktiv (Ausgang 4) [5.230] | Clock timer active (Output 4) [5.230] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.231` | `out1_block_if_no_flow` | "Kein Durchfluss" blockiert Ausgang (Ausgang 1) | "Kein Durchfluss" blockiert Ausgang (Output 1) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.232` | `out2_block_if_no_flow` | "Kein Durchfluss" blockiert Ausgang (Ausgang 2) | "Kein Durchfluss" blockiert Ausgang (Output 2) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.233` | `out3_block_if_no_flow` | "Kein Durchfluss" blockiert Ausgang (Ausgang 3) | "Kein Durchfluss" blockiert Ausgang (Output 3) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.234` | `out4_block_if_no_flow` | "Kein Durchfluss" blockiert Ausgang (Ausgang 4) | "Kein Durchfluss" blockiert Ausgang (Output 4) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.235` | `out1_next_light_program` | Hier klicken für Farbwechsel (Ausgang 1) | Hier klicken für Farbwechsel (Output 1) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.236` | `out2_next_light_program` | Hier klicken für Farbwechsel (Ausgang 2) | Hier klicken für Farbwechsel (Output 2) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.237` | `out3_next_light_program` | Hier klicken für Farbwechsel (Ausgang 3) | Hier klicken für Farbwechsel (Output 3) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.238` | `out4_next_light_program` | Hier klicken für Farbwechsel (Ausgang 4) | Hier klicken für Farbwechsel (Output 4) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.239` | `sw_update_required` | Software Update erforderlich (sw update required) | Software update required (sw update required) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.240` | `touch_beep_on_off` | Touch-Beep | Touch-Beep | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.241` | `ntp_sync_on_off` | Uhrzeit-Synchronisation mit dem Web | Synchronize time with Web | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.242` | `fm_connection_quality` | Verbindungsqualität | Connection quality | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.243` | `heating_at_vsp_low` | Heizen bei Pumpengeschwindigkeit "low" | Heizen bei Pumpengeschwindigkeit "low" | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.244` | `heating_at_vsp_med` | Heizen bei Pumpengeschwindigkeit "med" | Heizen bei Pumpengeschwindigkeit "med" | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.245` | `heating_at_vsp_high` | Heizen bei Pumpengeschwindigkeit "high" | Heizen bei Pumpengeschwindigkeit "high" | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.246` | `dosing_at_vsp_low` | Dosierung bei Pumpengeschwindigkeit "low" | Dosierung bei Pumpengeschwindigkeit "low" | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.247` | `dosing_at_vsp_med` | Dosierung bei Pumpengeschwindigkeit "med" | Dosierung bei Pumpengeschwindigkeit "med" | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.248` | `dosing_at_vsp_high` | Dosierung bei Pumpengeschwindigkeit "high" | Dosierung bei Pumpengeschwindigkeit "high" | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.249` | `pump_speed_smart_mode` | Geschwindigkeit im Smart Mode | Geschwindigkeit im Smart Mode | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.250` | `pump_speed_winter_mode` | Geschwindigkeit im Winter Mode | Geschwindigkeit im Winter Mode | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.251` | `pump_speed_frost_protection` | Geschwindigkeit im Frostschutz-Betrieb | Geschwindigkeit im Frostschutz-Betrieb | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.252` | `pump_use_frost_protection` | Frostüberwachung aktivieren | Activate frost protection | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.253` | `box_configuration` | Konfiguration wählen | Konfiguration wählen | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.254` | `pump_force_on_in_boost_mode` | Filterpumpe EIN im BOOST Mode erzwingen | Filterpumpe EIN im BOOST Mode erzwingen | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.255` | `keep_fm_config` | Bestehende Konfiguration erhalten | Bestehende Konfiguration erhalten | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.256` | `on_off_filter_pump_opmode` | Betriebsart Filterpumpe (on off filter pump opmode) | Operation mode Filter pump (on off filter pump opmode) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.257` | `control_box_used` | Ich verwende eine Smart&Easy Box | Ich verwende eine Smart&Easy Box | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.258` | `pool_light_with_programs_used` | Steuerung per Stromunterbrechung möglich | Steuerung per Stromunterbrechung möglich | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.259` | `last_home_screen` | Zuletzt gezeigte Startseite | Last home screen shown | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.260` | `fm_connection_status_detailed` | Verbindungsstaus (fm connection status detailed) | Control Module connection status (detailed) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.261` | `out1_function_no_heating` | Funktion OUT 1 (Ausgang 1) [5.261] | Funktion OUT 1 (Output 1) [5.261] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.262` | `out2_function_no_heating` | Funktion OUT 2 (Ausgang 2) [5.262] | Funktion OUT 2 (Output 2) [5.262] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.263` | `out3_function_no_heating` | Funktion OUT 3 (Ausgang 3) [5.263] | Funktion OUT 3 (Output 3) [5.263] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.264` | `out4_function_no_heating` | Funktion OUT 4 (Ausgang 4) [5.264] | Funktion OUT 4 (Output 4) [5.264] | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.265` | `fm_supported` | Durchflussmessung unterstützt | Flow measurement supported | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.266` | `fm_used` | Durchflussmessung genutzt | Flow measurement in use | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.267` | `heating_clock_timer1_active` | Zeitschaltuhr für Blockierung aktiv (heating clock timer1 active) | Zeitschaltuhr für Blockierung aktiv (heating clock timer1 active) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.268` | `heating_clock_timer2_active` | Zeitschaltuhr für Blockierung aktiv (heating clock timer2 active) | Zeitschaltuhr für Blockierung aktiv (heating clock timer2 active) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.269` | `heating_clock_timer3_active` | Zeitschaltuhr für Blockierung aktiv (heating clock timer3 active) | Zeitschaltuhr für Blockierung aktiv (heating clock timer3 active) | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.270` | `pump_speed_boost` | Geschwindigkeit im BOOST Mode | Geschwindigkeit im BOOST Mode | Firmware | sensor |  |  |  | ja | – | – | unbestimmt |
| `5.271` | `vsp_opmode_no_temp` | Betriebsart Filterpumpe (vsp opmode no temp) | Operation mode Filter pump (vsp opmode no temp) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.272` | `on_off_filter_pump_opmode_no_temp` | Betriebsart Filterpumpe (on off filter pump opmode no temp) | Operation mode Filter pump (on off filter pump opmode no temp) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.273` | `heating_at_pump_off_flow_on` | Heizen bei Pumpe AUS & Flow Signal AN | Heizen bei Pumpe AUS & Flow Signal AN | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.274` | `dosing_at_pump_off_flow_on` | Dosierung bei Pumpe AUS & Flow Signal AN | Dosierung bei Pumpe AUS & Flow Signal AN | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.275` | `flow_in_status` | Flow input state of the 230V input (unused on BNC paddle installations) | Flow input state of the 230V input (unused on BNC paddle installations) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.276` | `rtc_cal_pending` | Uhr neu kalibrieren | Uhr neu kalibrieren | Firmware | sensor |  |  |  | ja | – | ja | beide |
| `5.277` | `esp_variant` | ESP32 Version | ESP32 version | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.278` | `run_relay_stress_test` | Relais-Dauertest starten | Run relay stress test | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `5.279` | `simulate_relay_fault` | Relaisfehler simulieren | Simulate relay fault | abgeleitet | sensor |  |  |  | ja | – | ja | beide |
| `8.5` | `message_5` | Filterpumpe aus (kein Signal vom Paddelschalter) | Filter pump off (no signal from paddle switch) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.6` | `message_6` | Filterpumpe aus (kein 230V~ Signal von der Filterpumpe) | Filter pump off (no 230V~ signal from the filter pump) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.7` | `message_7` | Start-Verzögerung | Start delay (message 7) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.8` | `message_8` | Gas in der Zelle erkannt ! Salz-Elektrolyse gestoppt ! | Gas detection in the cell ! Salt electrolysis stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.9` | `message_9` | Redoxwert zu gering über mehrere Tage ! Salz-Elektrolyse läuft im Safe Mode ! | Redox reading too low for several days ! Salt electrolysis running in Safe Mode ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.10` | `message_10` | Redoxwert zu gering über mehrere Tage ! Salz-Elektrolyse gestoppt ! | Redox reading too low for several days ! Salt electrolysis stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.11` | `message_11` | Redoxwert zu gering über mehrere Tage | Redox reading too low for several days | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.12` | `message_12` | Redoxwert erhöht sich nicht wie erwartet ! Salz-Elektrolyse läuft im Safe Mode ! | Redox reading does not rise as expected ! Salt electrolysis running in Safe Mode ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.13` | `message_13` | Redoxwert erhöht sich nicht wie erwartet ! Salz-Elektrolyse gestoppt ! | Redox reading does not rise as expected ! Salt electrolysis stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.14` | `message_14` | Redoxwert erhöht sich nicht wie erwartet | Redox reading does not rise as expected | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.15` | `message_15` | pH-Wert reagiert nicht wie erwartet ! pH-Dosierung gestoppt ! | pH reading does not react as expected ! pH dosing stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.16` | `message_16` | Redox-Wert reagiert nicht wie erwartet ! Chlor-Dosierung gestoppt ! | Redox reading does not react as expected ! Chlorine dosing stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.17` | `message_17` | pH-Minus Kanister leer | pH-Minus canister empty | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.18` | `message_18` | pH-Plus Kanister leer | pH-Plus canister empty | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.19` | `message_19` | Salz-Gehalt zu gering ! Salz-Elektrolyse gestoppt ! | Salt level too low ! Salt electrolysis stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.20` | `message_20` | Salz-Gehalt zu gering ! Zellenschutz-Betrieb (geringe Produktion) ! | Salt level too low ! Cell protection mode (low production) ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.21` | `message_21` | Salzgehalt unter dem bevorzugten Wert | Salt level below preferred level | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.22` | `message_22` | Produktionsleistung der Salz-Elektrolyse zu gering | Salt electrolysis production low | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.23` | `message_23` | pH-Messwert zu hoch | pH reading too high | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.24` | `message_24` | pH-Messwert zu niedrig | pH reading too low | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.25` | `message_25` | Wassertemperatur zu gering Salz-Elektrolyse gestoppt | Water temperature too low Salt electrolysis stopped | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.26` | `message_26` | Wassertemperatur gering Salz-Elektrolyse gestoppt | Water temperature low Salt electrolysis stopped | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.27` | `message_27` | Wassertemperatur zu gering Zellenschutz-Betrieb (geringe Produktion) | Water temperature too low Cell protection mode (low production) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.28` | `message_28` | Redox-Messwert zu hoch | Redox reading too high | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.29` | `message_29` | Redox-Messwert zu gering | Redox reading too low | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.30` | `message_30` | Kein Zellenstrom | No cell current | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.31` | `message_31` | Tägliche Filter-Laufzeit möglicherweise zu kurz | Daily filtration time potentially too short | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.32` | `message_32` | Chlor Kanister leer | Chlorine canister empty | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.33` | `message_33` | Alles in Ordnung. Genießen Sie Ihren Pool! | Everything is OK. Enjoy your pool! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.37` | `message_37` | Verbindung zum Control Module verloren | Control Module: connection lost | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.38` | `message_38` | Verbindung zum Control Module instabil | Control Module: connection unstable | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.39` | `message_39` | Software Update erforderlich (message 39) | Software update required (message 39) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.40` | `message_40` | Fehler im Salzelektrolysesystem (0x01R) | Salt electrolysis system fault (0x01R) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.41` | `message_41` | Salzelektrolyse: keine Produktion | Salt electrolysis: no production | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.42` | `message_42` | Fehler im Salzelektrolysesystem (0x02V) | Salt electrolysis system fault (0x02V) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.43` | `message_43` | Tägliche pH-Dosierungsgrenze erreicht ! pH-Dosierung gestoppt ! | Daily pH dosing limit reached ! pH dosing stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.44` | `message_44` | Tägliche Chlordosierungsgrenze erreicht! Chlordosierung gestoppt ! | Daily chlorine dosing limit reached ! Chlorine dosing stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.45` | `message_45` | pH-Wert außerhalb des Bereichs ! pH-Dosierung und Desinfektion gestoppt ! | pH reading out of range ! pH dosing and disinfection stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.46` | `message_46` | Redox (mV) Messwert außerhalb des Bereichs ! Chlordosierung gestoppt ! | Redox (mV) reading out of range ! Chlorine dosing stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.47` | `message_47` | Redox (mV) Messwert außerhalb des Bereichs ! Salz-Elektrolyse gestoppt ! | Redox (mV) reading out of range ! Salt electrolysis stopped ! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `9` | `message_current` | Aktuelle Meldung | Current message | Firmware | sensor |  |  |  | – | ja | ja | both |
| `10` | `message_count` | Anzahl aktiver Meldungen | Active messages | Firmware | sensor |  |  |  | – | ja | ja | both |

## Auswahlmöglichkeiten

Per MQTT wird der Code übertragen, nicht die Beschriftung.

| Thema | Bezeichnung (de) | Möglichkeiten |
|---|---|---|
| `5.3` | pH Dosiermenge anpassen | 19.3=0,25-fach, 19.4=0,5-fach, 19.5=0,75-fach, 19.6=normal, 19.7=1,25-fach, 19.8=1,5-fach, 19.9=2-fach, 19.10=3-fach, 19.81=5-fach, 19.82=10-fach |
| `5.41` | Salzelektrolyse Betriebsart | 19.195=Auto (Redox-Regelung), 19.115=Auto plus+, 19.106=Konstante Produktion |
| `5.59` | pH-Dosierung pausieren für | 19.123=1 Stunde, 19.124=2 Stunden, 19.125=4 Stunden, 19.126=8 Stunden, 19.127=12 Stunden, 19.128=24 Stunden, 19.129=48 Stunden |
| `5.60` | Salzelektrolyse pausieren für | 19.123=1 Stunde, 19.124=2 Stunden, 19.125=4 Stunden, 19.126=8 Stunden, 19.127=12 Stunden, 19.128=24 Stunden, 19.129=48 Stunden |
| `5.63` | Dauer des BOOST Modes | 19.123=1 Stunde, 19.125=4 Stunden, 19.127=12 Stunden, 19.128=24 Stunden, 19.129=48 Stunden, 19.130=72 Stunden |
| `5.160` | Chlor-Dosierung pausieren für | 19.123=1 Stunde, 19.124=2 Stunden, 19.125=4 Stunden, 19.126=8 Stunden, 19.127=12 Stunden, 19.128=24 Stunden, 19.129=48 Stunden |
| `5.175` | Chlor Dosiermenge anpassen | 19.3=0,25-fach, 19.4=0,5-fach, 19.5=0,75-fach, 19.6=normal, 19.7=1,25-fach, 19.8=1,5-fach, 19.9=2-fach, 19.10=3-fach, 19.81=5-fach, 19.82=10-fach |
| `5.184` | Betriebsart Filterpumpe (vsp opmode) | 19.315=Low, 19.316=Med, 19.317=High, 19.346=Auto, 19.330=Smart, 19.338=Frost, 19.312=AUS |
| `5.186` | Betriebsart (auto\|ein\|aus) (Ausgang 1) | 19.311=EIN, 19.100=AUS, 19.345=Auto |
| `5.187` | Betriebsart (auto\|ein\|aus) (Ausgang 2) | 19.311=EIN, 19.100=AUS, 19.345=Auto |
| `5.188` | Betriebsart (auto\|ein\|aus) (Ausgang 3) | 19.311=EIN, 19.100=AUS, 19.345=Auto |
| `5.189` | Betriebsart (auto\|ein\|aus) (Ausgang 4) | 19.311=EIN, 19.100=AUS, 19.345=Auto |
| `5.256` | Betriebsart Filterpumpe (on off filter pump opmode) | 19.313=EIN, 19.346=Auto, 19.330=Smart, 19.338=Frost, 19.312=AUS |
| `5.271` | Betriebsart Filterpumpe (vsp opmode no temp) | 19.315=Low, 19.316=Med, 19.317=High, 19.346=Auto, 19.312=AUS |
| `5.272` | Betriebsart Filterpumpe (on off filter pump opmode no temp) | 19.313=EIN, 19.346=Auto, 19.312=AUS |
