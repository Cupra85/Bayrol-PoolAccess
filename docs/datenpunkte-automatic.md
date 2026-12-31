# Datenpunkte – Automatic (SALT und Cl-pH)

Firmwarestand der Tabelle: **v2.50 (260203-0001)**. Insgesamt **673** Datenpunkte.

Spalte *gesendet*: der Datenpunkt steht in der Senderliste der Firmware. Spalte *geprüft*: an einem realen Gerät bestätigt.

Beschriftungen stammen aus der Gerätefirmware oder sind verständlicher formuliert.

| Thema | Schlüssel | Bezeichnung (de) | Bezeichnung (en) | Name | Plattform | Einheit | Bereich | Werkswert | schreibbar | gesendet | geprüft | Variante |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `1` | `status` | Gerätestatus | Device status | Firmware | sensor |  |  |  | – | ja | ja | both |
| `4.2` | `ph_setpoint` | Gewünschter pH-Wert im Becken | Desired pH value in the pool | Firmware | number | pH | 6.2 … 8.2 | 7.2 | ja | – | ja | beide |
| `4.3` | `ph_upper_limit` | Warnmeldung bei pH-Wert über | Warning if pH value is above | Firmware | number | pH | 7.2 … 8.7 | 7.7 | ja | – | ja | beide |
| `4.4` | `ph_lower_limit` | Warnmeldung bei pH-Wert unter | Warning if pH value is below | Firmware | number | pH | 5.7 … 7.2 | 6.7 | ja | – | ja | beide |
| `4.5` | `ph_dos_time` | Zeitintervall für Dosierüberwachung | Time interval for dosing monitoring | Firmware | number | min | 60 … 600 | 60 | ja | – | ja | beide |
| `4.6` | `ph_in_pool` | pH-Messwert im Becken | pH reading in the pool | Firmware | number | pH | 6.0 … 8.0 | 7.2 | ja | – | ja | beide |
| `4.7` | `cal_ph_buffer_1` | pH-Wert der Pufferlösung | pH value of the buffer solution | Firmware | number | pH | 5.0 … 9.0 | 7.0 | ja | – | ja | beide |
| `4.8` | `cl_setpoint` | Gewünschter Chlorwert im Becken (DPD1) | Desired chlorine level in the pool (DPD1) | Firmware | number | mg/l | 0.3 … 3.0 | 0.7 | ja | – | ja | beide |
| `4.9` | `cl_dpd` | Chlorwert im Becken (DPD1) | Chlorine level in the pool (DPD1) | Firmware | number | mg/l | 0.0 … 5.0 | 0.0 | ja | – | ja | beide |
| `4.10` | `pool_volume` | Beckenvolumen | Pool volume | Firmware | number | m³ | 1 … 140 | 40 | ja | – | ja | beide |
| `4.11` | `pool_temp` | Beckentemperatur | Pool temperature | Firmware | number | °C | 5 … 40 | 28 | ja | – | ja | beide |
| `4.12` | `add_cl_dos_time` | Chlor-Dosierung starten für | Start chlorine dosing for | Firmware | number | min | 1 … 60 | 15 | ja | – | ja | cl-ph |
| `4.13` | `man_dos_mv_time` | Hand-Dosierung Chlor: Dauer | Manual chlorine dosing: duration | Firmware | number | min | 1 … 60 | 15 | ja | – | ja | beide |
| `4.14` | `man_dos_mv_delta` | Chlorwert erhöhen um | Raise chlorine level by | Firmware | number | mg/l | 0.0 … 3.0 | 0.5 | ja | – | ja | beide |
| `4.15` | `man_dos_ph_minus_time` | Hand-Dosierung pH-Minus: Dauer | Manual pH-minus dosing: duration | Firmware | number | min | 1 … 60 | 15 | ja | – | ja | beide |
| `4.16` | `man_dos_ph_minus_delta` | pH-Wert absenken um | Lower pH value by | Firmware | number | pH | 0.0 … 1.0 | 0.5 | ja | – | ja | beide |
| `4.17` | `man_dos_ph_plus_time` | Hand-Dosierung pH-Plus: Dauer | Manual pH-plus dosing: duration | Firmware | number | min | 1 … 60 | 15 | ja | – | – | unbestimmt |
| `4.18` | `man_dos_ph_plus_delta` | pH-Wert erhöhen um | Raise pH value by | Firmware | number | pH | 0.0 … 1.0 | 0.5 | ja | – | – | unbestimmt |
| `4.19` | `hw_cal_offset_ph` | HW Kalibrierung Offset pH | HW calibration offset pH | Firmware | number | mV | -60.0 … 60.0 | 0.0 | ja | – | ja | beide |
| `4.20` | `hw_cal_factor_ph` | HW Kalibrierung Faktor pH | HW calibration factor pH | Firmware | number | % | 90.0 … 110.0 | 100.0 | ja | – | ja | beide |
| `4.21` | `cal_ph_offset` | Kalibrierdaten pH Offset | Calibration data pH offset | Firmware | number | pH | -1.0 … 1.0 | 0.0 | ja | – | ja | beide |
| `4.22` | `cal_ph_slope` | Kalibrierdaten pH Steilheit | Calibration data pH slope | Firmware | number | mV/pH | 50.0 … 70.0 | 56.2 | ja | – | ja | beide |
| `4.23` | `hw_cal_offset_mv` | HW Kalibrierung Offset mV | HW calibration offset mV | Firmware | number | mV | -50 … 50 | 0 | ja | – | ja | beide |
| `4.24` | `hw_cal_factor_mv` | HW Kalibrierung Faktor mV | HW calibration factor mV | Firmware | number | % | 90.0 … 110.0 | 100.0 | ja | – | ja | beide |
| `4.25` | `cal_mv_offset` | Kalibrierdaten mV Offset | Calibration data mV offset | Firmware | number | mV | -100 … 100 | 0 | ja | – | ja | beide |
| `4.26` | `mv_upper_limit` | Warnmeldung bei Redoxwert über | Warning if redox value is above | Firmware | number | mV | 500 … 995 | 800 | ja | – | ja | beide |
| `4.27` | `mv_lower_limit` | Warnmeldung bei Redoxwert unter | Warning if redox value is below | Firmware | number | mV | 200 … 850 | 620 | ja | – | ja | beide |
| `4.28` | `mv_setpoint` | Sollwert für die Redox-Regelung | Setpoint for redox control | Firmware | number | mV | 400 … 950 | 720 | ja | – | ja | beide |
| `4.29` | `mv_dos_time` | Zeitintervall für Redoxüberwachung | Time interval for redox monitoring | Firmware | number | min | 60 … 600 | 60 | ja | – | ja | beide |
| `4.30` | `mv_dos_delta` | Annäherung für Redoxüberwachung | Approach for redox monitoring | Firmware | number | mV | 0 … 20 | 3 | ja | – | ja | beide |
| `4.31` | `cal_mv_buffer` | Redoxwert der Pufferlösung | Redox value of the buffer solution | Firmware | number | mV | 400 … 950 | 465 | ja | – | ja | beide |
| `4.32` | `pump_capacity_ph` | Dosierleistung der pH-Pumpe | pH pump capacity | Firmware | number | l/h | 0.3 … 6.0 | 2.2 | ja | – | ja | beide |
| `4.33` | `pump_capacity_mv` | Dosierleistung der Chlor-Pumpe | Chlorine pump capacity | Firmware | number | l/h | 0.3 … 6.0 | 2.2 | ja | – | ja | cl-ph |
| `4.34` | `ph_dos_delta` | Annäherung für Dosierüberwachung | Approach for dosing monitoring | Firmware | number | pH | 0.0 … 0.2 | 0.03 | ja | – | ja | beide |
| `4.35` | `suction_runtime_in_min` | Gewünschte Pumpen-Laufzeit | Desired pump runtime | Firmware | number | min | 1 … 5 | 1 | ja | – | ja | beide |
| `4.36` | `rinse_time` | Spüldauer | Rinsing time | Firmware | number | min | 1 … 5 | 5 | ja | – | ja | beide |
| `4.37` | `start_delay` | Einschalt-Verzögerung | Switch-on delay | Firmware | number | min | 0 … 60 | 5 | ja | – | ja | beide |
| `4.38` | `ph_dos_cycle` | Dosierzyklus pH | pH dosing cycle | Firmware | number | s | 15 … 300 | 60 | ja | – | ja | beide |
| `4.39` | `mv_dos_cycle` | Dosierzyklus Redox | Redox dosing cycle | Firmware | number | s | 15 … 300 | 60 | ja | – | ja | beide |
| `4.40` | `ph_base_p_range` | Basis p-Bereich pH ( 40m³ \| 2.2l/h \| normal ) | Base p-range pH (40 m³ \| 2.2 l/h \| normal) | Firmware | number | pH | 0.1 … 5.0 | 1.6 | ja | – | ja | beide |
| `4.41` | `mv_base_p_range_se` | Basis p-Bereich mV ( 40m³ \| 13g/h \| normal ) | Base p-range mV (40 m³ \| 13 g/h \| normal) | Firmware | number | mV | 0 … 300 | 10 | ja | – | ja | salt |
| `4.42` | `ph_base_min_dos_rate` | Basis Min. Dos. pH ( 40m³ \| 2.2l/h \| normal ) | Base min. dosing pH (40 m³ \| 2.2 l/h \| normal) | Firmware | number | % | 1 … 50 | 10 | ja | – | ja | beide |
| `4.43` | `mv_base_min_dos_rate_se_not_used` | Basis Min. Dos. mV ( 40m³ \| 13g/h \| normal ) | Base min. dosing mV (40 m³ \| 13 g/h \| normal) | Firmware | number | % | 1 … 50 | 20 | ja | – | ja | salt |
| `4.44` | `mv_filtered` | Redoxwert als Sollwert übernehmen | Use redox value as setpoint | Firmware | number | mV | 0 … 995 | 650 | ja | – | ja | beide |
| `4.45` | `ph_man_dos_base_time` | Basis Hand-Dos. pH ( 10m³ \| 2,2l/h \| 0,1pH ) | Base manual dosing pH (10 m³ \| 2.2 l/h \| 0.1 pH) | Firmware | number | s | 0 … 300 | 150 | ja | – | ja | beide |
| `4.46` | `mv_man_dos_base_time_se` | Basis Hand-Dos. Cl ( 10m³ \| 13g/h \| 0,1mg/l ) | Base manual dosing Cl (10 m³ \| 13 g/h \| 0.1 mg/l) | Firmware | number | s | 0 … 3600 | 240 | ja | – | ja | salt |
| `4.47` | `ph_dos_normal_per_cent` | Dosiermenge 'normal' anpassen (pH) | Adjust 'normal' dosing amount (pH) | Firmware | number | % | 20 … 300 | 100 | ja | – | ja | beide |
| `4.48` | `mv_dos_normal_per_cent_se` | Produktionsleistung 'normal' anpassen | Adjust 'normal' production rate | Firmware | number | % | 20 … 300 | 100 | ja | – | ja | salt |
| `4.49` | `cal_t_pool` | Pool-Temperatur (Thermometer) | Pool temperature (thermometer) | Firmware | number | °C | 0.0 … 50.0 | 28.0 | ja | – | ja | beide |
| `4.50` | `xxx_se_timer_runtime` | Salzelektrolyse Laufzeit des Zeitgebers | Salt electrolysis timer runtime | abgeleitet | number | min | 0 … 300 | 60 | ja | – | ja | salt |
| `4.51` | `se_polarity_cycle` | Polaritätswechsel nach | Polarity reversal after | Firmware | number | min | 60 … 480 | 300 | ja | – | ja | salt |
| `4.52` | `se_salt_warning_limit` | Vorwarngrenze Salzgehalt | Pre-warning limit salt level | Firmware | sensor | g/l | 0.0 … 10.0 | 2.5 | – | – | ja | salt |
| `4.53` | `se_salt_low_limit` | Zellschutz-Betrieb, wenn Salzgehalt unter | Cell protection mode if salt level is below | Firmware | sensor | g/l | 1.5 … 5.0 | 1.5 | – | – | ja | salt |
| `4.54` | `se_t_low_limit` | Zellschutz-Betrieb, wenn Temperatur unter | Cell protection mode if temperature is below | Firmware | sensor | °C | 10.0 … 15.0 | 12.0 | – | – | ja | salt |
| `4.55` | `cal_salt_pool` | Tatsächlicher Salz-Gehalt im Pool | Actual salt level in the pool | Firmware | number | g/l | 1.0 … 35.0 | 3.5 | ja | – | ja | salt |
| `4.56` | `cal_salt_offset` | Offset Salzmessung | Salt measurement offset | Firmware | number | g/l | -10.0 … 10.0 | 0.0 | ja | – | ja | salt |
| `4.57` | `cal_cond_pool` | Leitfähigkeit im Pool (Hand-Messung) | Conductivity in the pool (manual measurement) | Firmware | number | mS/cm | 1.0 … 60.0 | 6.0 | ja | – | ja | salt |
| `4.58` | `cal_cond_offset` | Offset Leitfähigkeit | Conductivity offset | Firmware | number | mS/cm | -10.0 … 10.0 | 0.0 | ja | – | ja | salt |
| `4.59` | `cal_t_offset` | Offset Temperatur | Temperature offset | Firmware | number | °C | -10.0 … 10.0 | 0.0 | ja | – | ja | beide |
| `4.60` | `hw_cal_offset_t` | HW Kalibrierung Offset Temperatur | HW calibration offset temperature | Firmware | number | Ohm | -50.0 … 50.0 | 0.0 | ja | – | – | unbestimmt |
| `4.61` | `hw_cal_factor_t` | HW Kalibrierung Faktor Temperatur | HW calibration factor temperature | Firmware | number | % | 90.0 … 110.0 | 100.0 | ja | – | – | unbestimmt |
| `4.62` | `hw_cal_offset_cond` | HW Kalibrierung Offset Leitfähigkeit | HW calibration offset conductivity | Firmware | number | mV | -500 … 500 | 0 | ja | – | ja | salt |
| `4.63` | `hw_cal_factor_cond` | HW Kalibrierung Faktor Leitfähigkeit | HW calibration factor conductivity | Firmware | number | % | 50.0 … 200.0 | 100.0 | ja | – | ja | salt |
| `4.64` | `se_test_power` | Produktionsleistung Salzelektrolyse | Salt electrolysis production rate | Firmware | number | % | 15 … 100 | 100 | ja | – | ja | salt |
| `4.65` | `xxx_se_test_cycle_time` | Salzelektrolyse Testzyklusdauer | Salt electrolysis test cycle time | abgeleitet | number | min | 1 … 10 | 1 | ja | – | ja | salt |
| `4.66` | `se_min_power` | Mindest-Produktionsleistung | Minimum production rate | Firmware | number | % | 15 … 100 | 100 | ja | – | – | unbestimmt |
| `4.67` | `sw_version` | Softwareversion (Parameter) | Software version (parameter) | abgeleitet | number |  | 0.0 … 5.0 | 2.5 | ja | – | ja | beide |
| `4.68` | `sw_date` | Softwaredatum | Software date | abgeleitet | number |  | 0 … 99999999 | 260203 | ja | – | ja | beide |
| `4.69` | `time_h` | Uhrzeit: Stunde | Time: hour | abgeleitet | number |  | 0 … 23 | 12 | ja | – | ja | beide |
| `4.70` | `time_min` | Uhrzeit: Minute | Time: minute | abgeleitet | number |  | 0 … 59 | 0 | ja | – | ja | beide |
| `4.71` | `time_s` | Uhrzeit: Sekunde | Time: second | abgeleitet | number |  | 0 … 59 | 0 | ja | – | ja | beide |
| `4.72` | `date_d` | Datum: Tag | Date: day | abgeleitet | number |  | 1 … 31 | 11 | ja | – | ja | beide |
| `4.73` | `date_m` | Datum: Monat | Date: month | abgeleitet | number |  | 1 … 12 | 5 | ja | – | ja | beide |
| `4.74` | `date_y` | Datum: Jahr | Date: year | abgeleitet | number |  | 20 … 50 | 20 | ja | – | ja | beide |
| `4.75` | `se_constant_power` | Produktionsleistung im Konstant Mode | Production rate in constant mode | Firmware | number | % | 15 … 100 | 100 | ja | – | ja | beide |
| `4.76` | `xxx_se_manual_polarity_cycle` | Salzelektrolyse Umpolzyklus von Hand | Salt electrolysis manual polarity cycle | abgeleitet | number | min | 0 … 1440 | 300 | ja | – | ja | beide |
| `4.77` | `se_manual_runtime_in_min` | Produktion stoppen nach | Stop production after | Firmware | number | min | 1 … 1440 | 60 | ja | – | ja | salt |
| `4.78` | `ph` | pH (allgemeiner Messwert) | pH (general reading) | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.79` | `ph_display` | Aktuelle pH-Anzeige | Current pH display | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.80` | `ph_pool` | Beckenmessung | Pool measurement | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.81` | `ph_buffer` | Puffer | Buffer | Firmware | sensor | pH | 0.0 … 9.9 | 7.0 | – | – | ja | beide |
| `4.82` | `redox` | Redox | Redox | abgeleitet | sensor | mV | 0 … 999 | 720 | – | – | ja | beide |
| `4.83` | `mv_display` | Aktuelle Redox-Anzeige | Current redox display | Firmware | sensor | mV | 0 … 999 | 720 | – | – | ja | beide |
| `4.84` | `mv_filtered_84` | Redox (gefiltert) | Redox (filtered) | Firmware | sensor | mV | 0 … 999 | 720 | – | – | ja | beide |
| `4.85` | `add_cl_dos_rest_time` | Restzeit Chlorzugabe | Chlorine addition: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | ja | beide |
| `4.86` | `man_dos_mv_rest_time` | Restzeit Hand-Dosierung Chlor | Manual chlorine dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | ja | beide |
| `4.87` | `man_dos_ph_minus_rest_time` | Restzeit Hand-Dosierung pH-Minus | Manual pH-minus dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | ja | beide |
| `4.88` | `man_dos_ph_plus_rest_time` | Restzeit Hand-Dosierung pH-Plus | Manual pH-plus dosing: remaining time | Firmware | sensor | min | 0 … 240 | 15 | – | – | – | unbestimmt |
| `4.89` | `ph_dos_rate` | Dosierleistung pH | pH dosing rate | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.90` | `mv_dos_rate` | Chlor Dosierleistung | Chlorine dosing output | abgeleitet | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.91` | `se_production_rate` | Produktionsleistung aktuell | Current production rate | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | salt |
| `4.92` | `delay_rest_time` | Restdauer der Einschalt-Verzögerung | Remaining switch-on delay | Firmware | sensor | min | 0 … 240 | 5 | – | – | ja | beide |
| `4.93` | `suction_rest_time` | Restzeit Ansaugen | Priming: remaining time | Firmware | sensor | min | 0 … 3 | 3 | – | – | ja | beide |
| `4.94` | `rinse_rest_time` | Restzeit Spülen | Rinsing: remaining time | Firmware | sensor | min | 0 … 5 | 5 | – | – | ja | beide |
| `4.95` | `add_cl_wait_rest_time` | Wartezeit nach Chlorzugabe | Waiting time after chlorine addition | Firmware | sensor | min | 0 … 10 | 5 | – | – | ja | beide |
| `4.96` | `ph_dos_monitoring_cycle` | Dos. Zeit pH | Dosing time pH | Firmware | sensor | min | 0 … 3000 | 60 | – | – | ja | beide |
| `4.97` | `mv_dos_monitoring_cycle` | Dos. Zeit mV | Dosing time mV | Firmware | sensor | min | 0 … 3000 | 60 | – | – | ja | beide |
| `4.98` | `temperature` | Temperatur | Temperature | Firmware | sensor | °C | -10.0 … 50.0 | 28.0 | – | – | ja | beide |
| `4.99` | `t_display` | Aktuelle Temperatur-Anzeige | Current temperature display | Firmware | sensor | °C | -10.0 … 50.0 | 28.0 | – | – | ja | beide |
| `4.100` | `salt` | Salzgehalt | Salt level | Firmware | sensor | g/l | 0.0 … 50.0 | 3.5 | – | – | ja | salt |
| `4.101` | `salt_display` | Aktuelle Anzeige Salzgehalt | Current salt level display | Firmware | sensor | g/l | 0.0 … 50.0 | 3.5 | – | – | ja | salt |
| `4.102` | `cond` | Leitfähigkeit | Conductivity | Firmware | sensor | mS/cm | 0.0 … 60.0 | 6.0 | – | – | ja | salt |
| `4.103` | `cond_display` | Aktuelle Anzeige Leitfähigkeit | Current conductivity display | Firmware | sensor | mS/cm | 0.0 … 60.0 | 6.0 | – | – | ja | salt |
| `4.104` | `se_voltage` | Zellen-Spannung | Cell voltage | Firmware | sensor | V | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.105` | `se_current` | Zellen-Strom | Cell current | Firmware | sensor | A | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.106` | `se_power` | Zellen-Leistung | Cell power | Firmware | sensor | W | 0 … 2000 | 0 | – | – | ja | salt |
| `4.107` | `u_bat` | Interne Batteriespannung | Internal battery voltage | Firmware | sensor | V | 0.0 … 5.0 | 0.0 | – | – | ja | beide |
| `4.108` | `se_test_cycle_rest_time` | Polaritätswechsel in (Testzyklus) | Polarity reversal in (test cycle) | Firmware | sensor |  | 0 … 600 | 0 | – | – | ja | salt |
| `4.109` | `sw_version_109` | Aktuelle Software-Version | Current software version | Firmware | sensor |  | 0.0 … 5.0 | 2.5 | – | – | ja | beide |
| `4.110` | `sw_date_110` | Aktueller Software Date Code | Current software date code | Firmware | sensor |  | 0 … 99999999 | 260203 | – | – | ja | beide |
| `4.111` | `se_rest_time` | Stopp der Produktion in | Production stops in | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.112` | `se_cycle_rest_time` | Polaritätswechsel in | Polarity reversal in | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.113` | `logging_cycle` | Speicherung der Log-Daten alle | Save log data every | Firmware | number | min | 1 … 60 | 5 | ja | – | ja | beide |
| `4.114` | `max_current_5_plates` | Max. Strom 5-Blatt-Zelle | Max. current 5-blade cell | Firmware | number | A | 5.0 … 15.0 | 9.2 | ja | – | ja | salt |
| `4.115` | `max_current_7_plates` | Max. Strom 7-Blatt-Zelle | Max. current 7-blade cell | Firmware | number | A | 5.0 … 15.0 | 13.0 | ja | – | ja | salt |
| `4.116` | `ph_manual_runtime_in_min` | Zeitbegrenzte pH-Dosierung: Dauer | Time-limited pH dosing: duration | Firmware | number | min | 1 … 30 | 5 | ja | – | ja | beide |
| `4.117` | `ph_manual_limit` | Zeitbegrenzte Dosierung beenden bei pH-Wert | End time-limited dosing at pH value | Firmware | number | pH | 6.5 … 7.5 | 7.0 | ja | – | ja | beide |
| `4.118` | `mv_switch_on_level` | Gewünschter Redoxbereich \| Minimum | Desired redox range \| minimum | Firmware | number | mV | 200 … 950 | 700 | ja | – | – | unbestimmt |
| `4.119` | `ram_se_time_since_last_reversal_in_s` | Zeit seit letztem Polaritätswechsel | Time since last polarity reversal | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.120` | `ram_se_op_time_in_min` | Betriebsstunden Zelle | Cell operating hours | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.121` | `ram_se_op_time_a_in_min` | Betriebsstunden Zelle (Polarität A) | Cell operating hours (polarity A) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.122` | `ram_se_op_time_b_in_min` | Betriebsstunden Zelle (Polarität B) | Cell operating hours (polarity B) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.123` | `t_set` | Heizung: Soll-Temperatur | Heating: target temperature | Firmware | number | °C | 4.0 … 40.0 | 28.0 | ja | – | ja | beide |
| `4.124` | `t_upper_limit` | Temperatur-Obergrenze | Temperature upper limit | abgeleitet | number | °C | 3.0 … 5.0 | 4.0 | ja | – | ja | beide |
| `4.125` | `se_plus_cl_delta_daily` | Chlor-Erhöhung durch tägliche plus+ Zyklen | Increase chlorine with daily plus+ cycles | Firmware | number | mg/l | 0.1 … 0.4 | 0.2 | ja | – | – | unbestimmt |
| `4.126` | `progress_percent` | Fortschritt in Prozent | Progress in percent | abgeleitet | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.127` | `progress_s` | Fortschritt in Sekunden | Progress in seconds | abgeleitet | sensor | s | 0 … 60 | 0 | – | – | ja | beide |
| `4.128` | `progress_min` | Fortschritt in Minuten | Progress in minutes | abgeleitet | sensor | min | 0 … 15 | 0 | – | – | ja | beide |
| `4.129` | `guest_guest` | Abmeldezeit Gast → Gast | Logout time guest → guest | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.130` | `guest_user` | Abmeldezeit Gast → Benutzer | Logout time guest → user | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.131` | `user_user` | Abmeldezeit Benutzer → Benutzer | Logout time user → user | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.132` | `user_service` | Abmeldezeit Benutzer → Service | Logout time user → service | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.133` | `customer_iel` | Abmeldezeit Kunde und IEL | Logout time customer and IEL | abgeleitet | number | min | 0 … 15 | 15 | ja | – | ja | beide |
| `4.134` | `guest` | Restzeit Anmeldung Gast | Guest session: remaining time | abgeleitet | sensor | min | 0 … 15 | 15 | – | – | ja | beide |
| `4.135` | `user` | Restzeit Anmeldung Benutzer | User session: remaining time | abgeleitet | sensor | min | 0 … 15 | 15 | – | – | ja | beide |
| `4.136` | `se_test_cycle_time_in_s` | Produktionsdauer Salzelektrolyse | Salt electrolysis production time | Firmware | number | s | 10 … 60 | 10 | ja | – | ja | salt |
| `4.137` | `salt_level_in_pool` | Gemessener Salzgehalt im Becken | Measured salt level in the pool | Firmware | sensor | g/l | 0.0 … 50.0 | 1.0 | – | – | ja | salt |
| `4.138` | `salt_to_add` | Benötigte Salzmenge | Required amount of salt | Firmware | sensor |  | 0.0 … 999.9 | 50.0 | – | – | ja | salt |
| `4.139` | `ph_pump_progress_in_s` | Laufzeit der pH-Pumpe | Runtime of the pH pump | Firmware | sensor | s | 0 … 300 | 0 | – | – | – | unbestimmt |
| `4.140` | `ph_cal_progress_in_s` | Kalibrierung pH: Fortschritt | pH calibration: progress | Firmware | sensor | s | 0 … 15 | 0 | – | – | ja | beide |
| `4.141` | `se_cover_factor` | Faktor bei geschlossener Poolabdeckung | Factor with closed pool cover | Firmware | number | % | 0 … 100 | 50 | ja | – | ja | beide |
| `4.142` | `mv_cal_progress_in_s` | Kalibrierung Redox: Fortschritt | Redox calibration: progress | Firmware | sensor | s | 0 … 15 | 0 | – | – | ja | beide |
| `4.143` | `daily_filter_time` | Tägliche Filterlaufzeit | Daily filter runtime | Firmware | number |  | 0.0 … 24.0 | 8.0 | ja | – | ja | beide |
| `4.144` | `salt_preferred_level` | Bevorzugter Salzgehalt | Preferred salt level | Firmware | number | g/l | 1.5 … 40.0 | 2.0 | ja | – | ja | salt |
| `4.145` | `min_daily_filter_time` | Empfohlene tägliche Umwälzdauer | Recommended daily circulation time | Firmware | sensor |  | 1 … 24 | 8 | – | – | ja | salt |
| `4.146` | `se_proposed_production_rate` | Empfohlene Produktionsleistung | Recommended production rate | Firmware | sensor | % | 15 … 100 | 100 | – | – | ja | salt |
| `4.147` | `se_daily_production` | Erwartete tägliche Chlor-Produktion | Expected daily chlorine production | Firmware | sensor | mg/l | 0.0 … 10.0 | 1.0 | – | – | ja | salt |
| `4.148` | `se_safe_mode_daily_production` | Tägliche Chlorproduktion im Safe Mode | Daily chlorine production in Safe Mode | Firmware | number | mg/l | 0.0 … 1.0 | 0.5 | ja | – | – | unbestimmt |
| `4.149` | `se_manual_power` | Zeitbegrenzte Produktion: Leistung | Time-limited production: power | Firmware | number | % | 15 … 100 | 100 | ja | – | ja | salt |
| `4.150` | `se_manual_limit` | Produktion stoppen bei einem Redoxwert von | Stop production at a redox value of | Firmware | number | mV | 400 … 950 | 720 | ja | – | – | unbestimmt |
| `4.151` | `invisible` | Interner Wert (unsichtbar) | Internal value (hidden) | abgeleitet | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.152` | `ph_manual_progress_in_min` | Zeitbegrenzte pH-Dosierung: Fortschritt | Time-limited pH dosing: progress | Firmware | sensor | min | 0 … 1440 | 0 | – | – | – | unbestimmt |
| `4.153` | `ph_pause_progress_in_min` | Pause pH-Dosierung: Fortschritt | pH dosing pause: progress | Firmware | sensor | min | 0 … 2880 | 0 | – | – | – | unbestimmt |
| `4.154` | `xxx_ph_pause_progress_in_h` | Pause pH-Dosierung: Fortschritt in Stunden | pH dosing pause: progress in hours | Firmware | sensor |  | 0 … 480 | 0 | – | – | – | unbestimmt |
| `4.155` | `ram_se_boost_progress_in_min` | Fortschritt BOOST Mode | BOOST mode progress | Firmware | sensor |  | -1 … 4320 | -1 | – | – | ja | salt |
| `4.156` | `se_manual_progress_in_min` | Zeitbegrenzte Produktion: Fortschritt | Time-limited production: progress | Firmware | sensor | min | 0 … 1440 | 0 | – | – | ja | salt |
| `4.157` | `se_pause_progress_in_min` | Pause Salzelektrolyse: Fortschritt | Electrolysis pause: progress | Firmware | sensor | min | 0 … 2880 | 0 | – | – | ja | salt |
| `4.158` | `mv_deadzone` | Zulässige Abweichung vom Sollwert (Totzone) | Permitted deviation from setpoint (dead zone) | Firmware | number | mV | 5 … 50 | 20 | ja | – | – | unbestimmt |
| `4.159` | `mv_stop_plus_limit` | Stop Plus+ Zyklen bei Sollwertüberschreitung um | Stop plus+ cycles when setpoint is exceeded by | Firmware | number | mV | 5 … 100 | 20 | ja | – | – | unbestimmt |
| `4.160` | `display_on_level` | Display-Helligkeit | Display brightness | abgeleitet | number | % | 10 … 100 | 100 | ja | – | ja | beide |
| `4.161` | `display_dim_level` | Display-Helligkeit gedimmt | Display brightness when dimmed | abgeleitet | number | % | 10 … 50 | 25 | ja | – | ja | beide |
| `4.162` | `se_plus_cl_delta_weekly` | Chlor-Erhöhung durch wöchentliche plus+ Zyklen | Increase chlorine with weekly plus+ cycles | Firmware | number | mg/l | 0.1 … 2.0 | 1.0 | ja | – | – | unbestimmt |
| `4.163` | `pool_volume_init` | Beckenvolumen (Erstinbetriebnahme) | Pool volume (initial setup) | Firmware | number | m³ | 1 … 140 | 40 | ja | – | ja | beide |
| `4.164` | `salt_preferred_level_init` | Bevorzugter Salzgehalt (Erstinbetriebnahme) | Preferred salt level (initial setup) | Firmware | number | g/l | 1.5 … 40.0 | 2.0 | ja | – | ja | salt |
| `4.165` | `se_t_off_limit` | Elektrolyse stoppt, wenn Temperatur unter | Electrolysis stops if temperature is below | Firmware | sensor | °C | 1.0 … 15.0 | 3.0 | – | – | ja | salt |
| `4.166` | `se_salt_off_limit` | Elektrolyse stoppen, wenn Salzgehalt unter | Stop electrolysis if salt level is below | Firmware | sensor | g/l | 0.1 … 5.0 | 1.2 | – | – | ja | salt |
| `4.167` | `din_flow` | Digitaleingang Durchfluss (Rohwert) | Digital input flow (raw) | abgeleitet | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.168` | `din_level_ph` | Digitaleingang Niveau pH (Rohwert) | Digital input pH level (raw) | abgeleitet | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.169` | `din_cover` | Digitaleingang Abdeckung (Rohwert) | Digital input cover (raw) | abgeleitet | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.170` | `max_current_a` | Max. Strom A | Max. current A | Firmware | sensor | A | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.171` | `max_current_b` | Max. Strom B | Max. current B | Firmware | sensor | A | 0.0 … 30.0 | 0.0 | – | – | ja | salt |
| `4.172` | `u_bat_overview` | Batterie | Battery | Firmware | sensor | V | 0.0 … 5.0 | 0.0 | – | – | ja | beide |
| `4.173` | `average_production_rate` | Durchschnittliche Produktionsrate | Average production rate | abgeleitet | number |  | 1 … 50 | 12 | ja | – | ja | salt |
| `4.174` | `average_production_rate_5_plates` | Durchschnittliche Produktionsrate (5-Blatt-Zelle) | Average production rate (5-plate cell) | abgeleitet | number |  | 1 … 50 | 12 | ja | – | ja | salt |
| `4.175` | `average_production_rate_7_plates` | Durchschnittliche Produktionsrate (7-Blatt-Zelle) | Average production rate (7-plate cell) | abgeleitet | number |  | 1 … 50 | 20 | ja | – | ja | salt |
| `4.176` | `ram_power_on_time_in_min` | Gesamt Betriebsstunden Gerät | Total device operating hours | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.177` | `ram_se_op_time_x_power_a_in_min` | Gewichtete Betriebsstunden Zelle (Pol. A) | Weighted cell operating hours (pol. A) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.178` | `ram_se_op_time_x_power_b_in_min` | Gewichtete Betriebsstunden Zelle (Pol. B) | Weighted cell operating hours (pol. B) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.179` | `ram_se_plus_time_in_s` | Plus+ Zyklus Timer | Plus+ cycle timer | Firmware | sensor |  | 0 … 34560 | 0 | – | – | ja | salt |
| `4.180` | `ram_se_polarity` | Aktuelle Polarität 0/1 | Current polarity 0/1 | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.181` | `gas_detection_level` | Empfindlichkeit der Gas-Erkennung | Gas detection sensitivity | Firmware | number | % | 10 … 200 | 100 | ja | – | ja | salt |
| `4.182` | `ph_minus` | pH-Minus | pH-Minus | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | ja | beide |
| `4.183` | `ph_plus` | pH-Plus | pH-Plus | Firmware | sensor | pH | 0.0 … 9.9 | 7.2 | – | – | – | unbestimmt |
| `4.184` | `salt_block_ph` | Salzgehalt bei pH-Sperre | Salt level at pH lock | Firmware | sensor | g/l | 0.0 … 50.0 | 3.5 | – | – | ja | salt |
| `4.185` | `cond_block_ph` | Leitfähigkeit bei pH-Sperre | Conductivity at pH lock | Firmware | sensor | mS/cm | 0.0 … 60.0 | 6.0 | – | – | ja | salt |
| `4.186` | `last_power_off_duration_in_s` | Dauer der letzten Stromunterbrechung | Duration of last power failure | abgeleitet | sensor | s | 0 … 999999 | 0 | – | – | ja | beide |
| `4.187` | `ram_function_status` | Funktionsstatus (intern) | Function status (internal) | abgeleitet | sensor |  | 0 … 2147483647 | 0 | – | – | ja | beide |
| `4.188` | `se_op_time_x_power_in_min` | Gewichtete Betriebsstunden Zelle ( Zeit * % ) | Weighted cell operating hours (time * %) | Firmware | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.189` | `ram_mv_mon_set_time_in_s` | Redox-Überwachung Sollwert: Zeit | Redox setpoint monitoring: time | abgeleitet | sensor | s | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.190` | `ram_timestamp_32_bit_lower` | Zeitstempel intern (unterer Teil) | Internal timestamp (lower part) | abgeleitet | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.191` | `ram_timestamp_32_bit_upper` | Zeitstempel intern (oberer Teil) | Internal timestamp (upper part) | abgeleitet | sensor |  | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.192` | `ph_0_01` | pH (zwei Nachkommastellen) | pH (two decimals) | abgeleitet | sensor | pH | 0.0 … 9.99 | 7.2 | – | – | ja | beide |
| `4.193` | `ram_mv_mon_rise_time_in_s` | Redox-Überwachung Anstieg: Zeit | Redox rise monitoring: time | abgeleitet | sensor | s | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.194` | `ram_mv_mon_set_active_time_in_s` | Redox-Überwachung Sollwert: aktive Zeit | Redox setpoint monitoring: active time | abgeleitet | sensor | s | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.195` | `ram_mv_mon_rise_active_time_in_s` | Redox-Überwachung Anstieg: aktive Zeit | Redox rise monitoring: active time | abgeleitet | sensor | s | 0 … 16777215 | 0 | – | – | ja | salt |
| `4.196` | `se_desired_production_rate` | Produktionsleistung Sollwert | Production rate setpoint | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | salt |
| `4.197` | `adc1_delta_old_new` | ADC 1 Differenz alt/neu | ADC 1 difference old/new | abgeleitet | number |  | -9999 … 9999 | 0 | ja | – | ja | beide |
| `4.198` | `adc1_cal_offset` | Kalibrier-Offset ADC 1 | ADC 1 calibration offset | abgeleitet | number |  | -9999 … 9999 | 0 | ja | – | ja | beide |
| `4.199` | `mv_manual_progress_in_min` | Zeitbegrenzte Chlor-Dosierung: Fortschritt | Time-limited chlorine dosing: progress | Firmware | sensor | min | 0 … 1440 | 0 | – | – | ja | cl-ph |
| `4.200` | `mv_pause_progress_in_min` | Pause Chlor-Dosierung: Fortschritt | Chlorine dosing pause: progress | Firmware | sensor | min | 0 … 2880 | 0 | – | – | ja | cl-ph |
| `4.201` | `mv_manual_runtime_in_min` | Zeitbegrenzte Chlor-Dosierung: Dauer | Time-limited chlorine dosing: duration | Firmware | number | min | 1 … 30 | 5 | ja | – | ja | cl-ph |
| `4.202` | `mv_manual_limit` | Zeitbegrenzte Dosierung beenden bei Redox-Wert | End time-limited dosing at redox value | Firmware | number | mV | 500 … 999 | 720 | ja | – | ja | cl-ph |
| `4.203` | `mv_pump_progress_in_s` | Laufzeit der Chlor-Pumpe | Runtime of the chlorine pump | Firmware | sensor | s | 0 … 300 | 0 | – | – | ja | cl-ph |
| `4.204` | `mv` | Redox (allgemeiner Messwert) | Redox (general reading) | Firmware | sensor | mV | 0 … 999 | 720 | – | – | ja | cl-ph |
| `4.205` | `din_level_cl` | Digitaleingang Niveau Chlor (Rohwert) | Digital input chlorine level (raw) | abgeleitet | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.206` | `din_flow_230` | Digitaleingang Filterpumpe 230 V (Rohwert) | Digital input filter pump 230 V (raw) | abgeleitet | sensor |  | 0 … 1 | 0 | – | – | ja | beide |
| `4.207` | `mv_base_p_range_cl` | Basis p-Bereich mV ( 40m³ \| 2.2l/h \| normal ) | Base p-range mV (40 m³ \| 2.2 l/h \| normal) | Firmware | number | mV | 0 … 300 | 160 | ja | – | ja | cl-ph |
| `4.208` | `mv_base_min_dos_rate_cl` | Basis Min. Dos. mV ( 40m³ \| 2.2l/h \| normal ) | Base min. dosing mV (40 m³ \| 2.2 l/h \| normal) | Firmware | number | % | 1 … 50 | 10 | ja | – | ja | cl-ph |
| `4.209` | `mv_dos_normal_per_cent_cl` | Dosiermenge 'normal' anpassen (Redox) | Adjust 'normal' dosing amount (redox) | Firmware | number | % | 20 … 300 | 100 | ja | – | ja | cl-ph |
| `4.210` | `mv_man_dos_base_time_cl` | Basis Hand-Dos. Cl ( 10m³ \| 2,2l/h \| 0,1mg/l ) | Base manual dosing Cl (10 m³ \| 2.2 l/h \| 0.1 mg/l) | Firmware | number | s | 0 … 3600 | 150 | ja | – | ja | cl-ph |
| `4.211` | `no_of_eventlog_events` | Anzahl der Protokolleinträge | Number of log entries | abgeleitet | sensor |  | 0 … 9999 | 0 | – | – | ja | beide |
| `4.212` | `no_of_messages` | Anzahl der Meldungen | Number of messages | abgeleitet | sensor |  | 0 … 99 | 0 | – | – | ja | beide |
| `4.213` | `se_t_off_limit_213` | Elektrolyse stoppen, wenn Temperatur unter | Stop electrolysis if temperature is below | Firmware | number | °C | 3 … 20 | 10 | ja | – | ja | salt |
| `4.214` | `cond_u_adc` | Leitfähigkeit ADC Spannung | Conductivity ADC voltage | Firmware | sensor | mV | 0 … 99999 | 500 | – | – | ja | salt |
| `4.215` | `gas_alarm_set_limit` | Gas-Alarm, wenn < | Gas alarm if < | Firmware | sensor | mV | 0 … 99999 | 0 | – | – | ja | salt |
| `4.216` | `gas_alarm_reset_limit` | Gas-Alarm Ende, wenn > | Gas alarm ends if > | Firmware | sensor | mV | 0 … 99999 | 0 | – | – | ja | salt |
| `4.217` | `pump_capacity_ph_6l` | Dosierleistung der pH-Pumpe (6-l/h-Gerät) | pH pump capacity (6 l/h device) | Firmware | number | l/h | 0.3 … 6.0 | 4.4 | ja | – | – | unbestimmt |
| `4.218` | `pump_capacity_mv_6l` | Dosierleistung der Chlor-Pumpe (6-l/h-Gerät) | Chlorine pump capacity (6 l/h device) | Firmware | number | l/h | 0.3 … 6.0 | 4.4 | ja | – | ja | cl-ph |
| `4.219` | `hw_cal_offset_cond_correction_v1_60` | HW Kalibrierung Offset Leitfähigkeit v1.60 | HW calibration offset conductivity v1.60 | Firmware | number | mV | -500 … 500 | 0 | ja | – | ja | salt |
| `4.220` | `t_act` | Temperatur (Kalibrierung) | Temperature (calibration) | Firmware | sensor | °C | -10.0 … 50.0 | 28.0 | – | – | ja | beide |
| `4.221` | `pump_clock_timer1_start_time` | Filterpumpe Zeitschaltuhr 1: Startzeit | Filter pump timer 1: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.222` | `pump_clock_timer1_stop_time` | Filterpumpe Zeitschaltuhr 1: Stoppzeit | Filter pump timer 1: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.223` | `pump_clock_timer1_weekdays` | Filterpumpe Zeitschaltuhr 1: Wochentage | Filter pump timer 1: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.224` | `pump_clock_timer2_start_time` | Filterpumpe Zeitschaltuhr 2: Startzeit | Filter pump timer 2: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.225` | `pump_clock_timer2_stop_time` | Filterpumpe Zeitschaltuhr 2: Stoppzeit | Filter pump timer 2: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.226` | `pump_clock_timer2_weekdays` | Filterpumpe Zeitschaltuhr 2: Wochentage | Filter pump timer 2: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.227` | `pump_clock_timer3_start_time` | Filterpumpe Zeitschaltuhr 3: Startzeit | Filter pump timer 3: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.228` | `pump_clock_timer3_stop_time` | Filterpumpe Zeitschaltuhr 3: Stoppzeit | Filter pump timer 3: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.229` | `pump_clock_timer3_weekdays` | Filterpumpe Zeitschaltuhr 3: Wochentage | Filter pump timer 3: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.230` | `out1_clock_timer1_start_time` | Ausgang 1 Zeitschaltuhr 1: Startzeit | Output 1 timer 1: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.231` | `out1_clock_timer1_stop_time` | Ausgang 1 Zeitschaltuhr 1: Stoppzeit | Output 1 timer 1: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.232` | `out1_clock_timer1_weekdays` | Ausgang 1 Zeitschaltuhr 1: Wochentage | Output 1 timer 1: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.233` | `out1_clock_timer2_start_time` | Ausgang 1 Zeitschaltuhr 2: Startzeit | Output 1 timer 2: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.234` | `out1_clock_timer2_stop_time` | Ausgang 1 Zeitschaltuhr 2: Stoppzeit | Output 1 timer 2: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.235` | `out1_clock_timer2_weekdays` | Ausgang 1 Zeitschaltuhr 2: Wochentage | Output 1 timer 2: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.236` | `out1_clock_timer3_start_time` | Ausgang 1 Zeitschaltuhr 3: Startzeit | Output 1 timer 3: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.237` | `out1_clock_timer3_stop_time` | Ausgang 1 Zeitschaltuhr 3: Stoppzeit | Output 1 timer 3: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.238` | `out1_clock_timer3_weekdays` | Ausgang 1 Zeitschaltuhr 3: Wochentage | Output 1 timer 3: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.239` | `rssi_from_client` | Steuerbox RSSI | Control box RSSI | Firmware | sensor |  | -1000 … 1000 | 0 | – | – | ja | beide |
| `4.240` | `rtc_utc_offset_in_s` | Lokale Zeit = UTC + diese Differenz | Local time = UTC + this difference | Firmware | number | s | -86400 … 86400 | 0 | ja | – | ja | beide |
| `4.241` | `out2_clock_timer1_start_time` | Ausgang 2 Zeitschaltuhr 1: Startzeit | Output 2 timer 1: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.242` | `out2_clock_timer1_stop_time` | Ausgang 2 Zeitschaltuhr 1: Stoppzeit | Output 2 timer 1: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.243` | `out2_clock_timer1_weekdays` | Ausgang 2 Zeitschaltuhr 1: Wochentage | Output 2 timer 1: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.244` | `out2_clock_timer2_start_time` | Ausgang 2 Zeitschaltuhr 2: Startzeit | Output 2 timer 2: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.245` | `out2_clock_timer2_stop_time` | Ausgang 2 Zeitschaltuhr 2: Stoppzeit | Output 2 timer 2: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.246` | `out2_clock_timer2_weekdays` | Ausgang 2 Zeitschaltuhr 2: Wochentage | Output 2 timer 2: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.247` | `out2_clock_timer3_start_time` | Ausgang 2 Zeitschaltuhr 3: Startzeit | Output 2 timer 3: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.248` | `out2_clock_timer3_stop_time` | Ausgang 2 Zeitschaltuhr 3: Stoppzeit | Output 2 timer 3: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.249` | `out2_clock_timer3_weekdays` | Ausgang 2 Zeitschaltuhr 3: Wochentage | Output 2 timer 3: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.250` | `out3_clock_timer1_start_time` | Ausgang 3 Zeitschaltuhr 1: Startzeit | Output 3 timer 1: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.251` | `out3_clock_timer1_stop_time` | Ausgang 3 Zeitschaltuhr 1: Stoppzeit | Output 3 timer 1: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.252` | `out3_clock_timer1_weekdays` | Ausgang 3 Zeitschaltuhr 1: Wochentage | Output 3 timer 1: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.253` | `out3_clock_timer2_start_time` | Ausgang 3 Zeitschaltuhr 2: Startzeit | Output 3 timer 2: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.254` | `out3_clock_timer2_stop_time` | Ausgang 3 Zeitschaltuhr 2: Stoppzeit | Output 3 timer 2: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.255` | `out3_clock_timer2_weekdays` | Ausgang 3 Zeitschaltuhr 2: Wochentage | Output 3 timer 2: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.256` | `out3_clock_timer3_start_time` | Ausgang 3 Zeitschaltuhr 3: Startzeit | Output 3 timer 3: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.257` | `out3_clock_timer3_stop_time` | Ausgang 3 Zeitschaltuhr 3: Stoppzeit | Output 3 timer 3: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.258` | `out3_clock_timer3_weekdays` | Ausgang 3 Zeitschaltuhr 3: Wochentage | Output 3 timer 3: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.259` | `out4_clock_timer1_start_time` | Ausgang 4 Zeitschaltuhr 1: Startzeit | Output 4 timer 1: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.260` | `out4_clock_timer1_stop_time` | Ausgang 4 Zeitschaltuhr 1: Stoppzeit | Output 4 timer 1: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.261` | `out4_clock_timer1_weekdays` | Ausgang 4 Zeitschaltuhr 1: Wochentage | Output 4 timer 1: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.262` | `out4_clock_timer2_start_time` | Ausgang 4 Zeitschaltuhr 2: Startzeit | Output 4 timer 2: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.263` | `out4_clock_timer2_stop_time` | Ausgang 4 Zeitschaltuhr 2: Stoppzeit | Output 4 timer 2: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.264` | `out4_clock_timer2_weekdays` | Ausgang 4 Zeitschaltuhr 2: Wochentage | Output 4 timer 2: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.265` | `out4_clock_timer3_start_time` | Ausgang 4 Zeitschaltuhr 3: Startzeit | Output 4 timer 3: start time | Firmware | number | s | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.266` | `out4_clock_timer3_stop_time` | Ausgang 4 Zeitschaltuhr 3: Stoppzeit | Output 4 timer 3: stop time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.267` | `out4_clock_timer3_weekdays` | Ausgang 4 Zeitschaltuhr 3: Wochentage | Output 4 timer 3: weekdays | Firmware | number |  | 0 … 127 | 0 | ja | – | ja | beide |
| `4.268` | `out1_clock_timer1_light_program` | Ausgang 1 Zeitschaltuhr 1: Lichtprogramm | Output 1 timer 1: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.269` | `out1_clock_timer2_light_program` | Ausgang 1 Zeitschaltuhr 2: Lichtprogramm | Output 1 timer 2: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.270` | `out1_clock_timer3_light_program` | Ausgang 1 Zeitschaltuhr 3: Lichtprogramm | Output 1 timer 3: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.271` | `out2_clock_timer1_light_program` | Ausgang 2 Zeitschaltuhr 1: Lichtprogramm | Output 2 timer 1: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.272` | `out2_clock_timer2_light_program` | Ausgang 2 Zeitschaltuhr 2: Lichtprogramm | Output 2 timer 2: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.273` | `out2_clock_timer3_light_program` | Ausgang 2 Zeitschaltuhr 3: Lichtprogramm | Output 2 timer 3: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.274` | `out3_clock_timer1_light_program` | Ausgang 3 Zeitschaltuhr 1: Lichtprogramm | Output 3 timer 1: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.275` | `out3_clock_timer2_light_program` | Ausgang 3 Zeitschaltuhr 2: Lichtprogramm | Output 3 timer 2: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.276` | `out3_clock_timer3_light_program` | Ausgang 3 Zeitschaltuhr 3: Lichtprogramm | Output 3 timer 3: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.277` | `out4_clock_timer1_light_program` | Ausgang 4 Zeitschaltuhr 1: Lichtprogramm | Output 4 timer 1: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.278` | `out4_clock_timer2_light_program` | Ausgang 4 Zeitschaltuhr 2: Lichtprogramm | Output 4 timer 2: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.279` | `out4_clock_timer3_light_program` | Ausgang 4 Zeitschaltuhr 3: Lichtprogramm | Output 4 timer 3: light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.280` | `out1_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 1) | ON time for program reset (Output 1) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.281` | `out1_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 1) | OFF time for program reset (Output 1) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.282` | `out1_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 1) | ON time for program change (Output 1) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.283` | `out1_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 1) | OFF time for program change (Output 1) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.284` | `out2_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 2) | ON time for program reset (Output 2) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.285` | `out2_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 2) | OFF time for program reset (Output 2) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.286` | `out2_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 2) | ON time for program change (Output 2) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.287` | `out2_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 2) | OFF time for program change (Output 2) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.288` | `out3_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 3) | ON time for program reset (Output 3) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.289` | `out3_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 3) | OFF time for program reset (Output 3) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.290` | `out3_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 3) | ON time for program change (Output 3) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.291` | `out3_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 3) | OFF time for program change (Output 3) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.292` | `out4_light_reset_on_time` | EIN Dauer für Programm-Reset (Ausgang 4) | ON time for program reset (Output 4) | Firmware | number | s | 0.0 … 10.0 | 1.0 | ja | – | ja | beide |
| `4.293` | `out4_light_reset_off_time` | AUS Dauer für Programm-Reset (Ausgang 4) | OFF time for program reset (Output 4) | Firmware | number | s | 0.0 … 10.0 | 2.5 | ja | – | ja | beide |
| `4.294` | `out4_light_next_program_on_time` | EIN Dauer für Programmwechsel (Ausgang 4) | ON time for program change (Output 4) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.295` | `out4_light_next_program_off_time` | AUS Dauer für Programmwechsel (Ausgang 4) | OFF time for program change (Output 4) | Firmware | number | s | 0.01 … 10.0 | 0.1 | ja | – | ja | beide |
| `4.296` | `heating_hysteresis` | Heizung: Hysterese | Heating: hysteresis | Firmware | number | °C | 0.1 … 2.0 | 0.5 | ja | – | ja | beide |
| `4.297` | `frost_protection_temp` | Frostschutz bei Wassertemperatur unter | Frost protection below water temperature | Firmware | number | °C | 0.0 … 10.0 | 2.0 | ja | – | ja | beide |
| `4.298` | `frost_protection_hysteresis` | Frostschutz: Hysterese | Frost protection: hysteresis | Firmware | number | °C | 0.1 … 2.0 | 0.5 | ja | – | ja | beide |
| `4.299` | `frost_protection_min_runtime` | Mindest-Laufzeit im Frostschutzbetrieb | Minimum runtime in frost protection mode | Firmware | number | min | 0 … 720 | 15 | ja | – | ja | beide |
| `4.300` | `pump_smart_start_time` | Start-Uhrzeit im Smart Mode | Start time in Smart mode | Firmware | number |  | 0 … 86400 | 28800 | ja | – | ja | beide |
| `4.301` | `pump_smart_runtime_t_30` | Tägliche Pumpenlaufzeit bei 30°C [hh:mm] | Daily pump runtime at 30°C [hh:mm] | Firmware | number |  | 0 … 86400 | 54000 | ja | – | ja | beide |
| `4.302` | `pump_smart_runtime_t_12` | Tägliche Pumpenlaufzeit bei 12°C [hh:mm] | Daily pump runtime at 12°C [hh:mm] | Firmware | number |  | 0 … 86400 | 21600 | ja | – | ja | beide |
| `4.303` | `pump_winter_runtime` | Tägliche Laufzeit im Winter Mode (<12°C) [hh:mm] | Daily runtime in Winter mode (<12°C) [hh:mm] | Firmware | number |  | 0 … 86400 | 10800 | ja | – | ja | beide |
| `4.304` | `fm_signal_strength` | Steuerbox Signalstärke | Control box signal strength | Firmware | sensor | % | 0 … 100 | 0 | – | – | ja | beide |
| `4.305` | `out1_manual_light_program` | Ausgang 1 Lichtprogramm wählen | Output 1 select light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.306` | `out2_manual_light_program` | Ausgang 2 Lichtprogramm wählen | Output 2 select light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.307` | `out3_manual_light_program` | Ausgang 3 Lichtprogramm wählen | Output 3 select light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.308` | `out4_manual_light_program` | Ausgang 4 Lichtprogramm wählen | Output 4 select light program | Firmware | number |  | 1 … 20 | 1 | ja | – | ja | beide |
| `4.309` | `heating_clock_timer1_start_time` | Heizung Sperrzeit 1: Startzeit | Heating lockout 1: start time | Firmware | number | s | 0 … 86400 | 0 | ja | – | ja | beide |
| `4.310` | `heating_clock_timer1_stop_time` | Heizung Sperrzeit 1: Stoppzeit | Heating lockout 1: stop time | Firmware | number | s | 0 … 86400 | 32400 | ja | – | ja | beide |
| `4.311` | `heating_clock_timer1_weekdays` | Heizung Sperrzeit 1: Wochentage | Heating lockout 1: weekdays | Firmware | number |  | 0 … 127 | 127 | ja | – | ja | beide |
| `4.312` | `heating_clock_timer2_start_time` | Heizung Sperrzeit 2: Startzeit | Heating lockout 2: start time | Firmware | number | s | 0 … 86400 | 43200 | ja | – | ja | beide |
| `4.313` | `heating_clock_timer2_stop_time` | Heizung Sperrzeit 2: Stoppzeit | Heating lockout 2: stop time | Firmware | number | s | 0 … 86400 | 50400 | ja | – | ja | beide |
| `4.314` | `heating_clock_timer2_weekdays` | Heizung Sperrzeit 2: Wochentage | Heating lockout 2: weekdays | Firmware | number |  | 0 … 127 | 127 | ja | – | ja | beide |
| `4.315` | `heating_clock_timer3_start_time` | Heizung Sperrzeit 3: Startzeit | Heating lockout 3: start time | Firmware | number | s | 0 … 86400 | 64800 | ja | – | ja | beide |
| `4.316` | `heating_clock_timer3_stop_time` | Heizung Sperrzeit 3: Stoppzeit | Heating lockout 3: stop time | Firmware | number | s | 0 … 86400 | 86400 | ja | – | ja | beide |
| `4.317` | `heating_clock_timer3_weekdays` | Heizung Sperrzeit 3: Wochentage | Heating lockout 3: weekdays | Firmware | number |  | 0 … 127 | 127 | ja | – | ja | beide |
| `4.318` | `ram_pump_smart_runtime_in_s` | Filterlaufzeit Smart Mode (intern) | Smart mode runtime (internal) | abgeleitet | sensor | s | 0 … 16777215 | 0 | – | – | ja | beide |
| `4.319` | `pump_smart_date_code` | Smart Mode Datum (intern) | Smart mode date (internal) | abgeleitet | number |  | 0 … 999999 | 0 | ja | – | ja | beide |
| `4.320` | `pump_smart_planned_runtime` | Geplante Laufzeit heute (Smart Mode) | Planned runtime today (Smart mode) | Firmware | sensor |  | 0 … 86400 | 0 | – | – | – | unbestimmt |
| `4.321` | `pump_smart_expired_runtime` | Bisherige Laufzeit heute | Runtime so far today | Firmware | sensor |  | 0 … 86400 | 0 | – | – | ja | beide |
| `4.322` | `pump_smart_t_average` | Durchschnittliche Wassertemperatur | Average water temperature | Firmware | sensor | °C | -10.0 … 50.0 | 0.0 | – | – | ja | beide |
| `4.323` | `rtc_cal_offset_s_per_24h` | Korrektur der Uhrzeit in 24 Stunden | Clock correction in 24 hours | Firmware | number | s | -42.0 … 42.0 | 0.0 | ja | – | ja | beide |
| `4.324` | `se_off_on_total` | Salzelektrolyse AUS > EIN-Zyklen (insgesamt) | Salt electrolysis OFF > ON cycles (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.325` | `se_off_on_today` | Salzelektrolyse AUS > EIN-Zyklen (heute) | Salt electrolysis OFF > ON cycles (today) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.326` | `se_polarity_changes_total` | Polaritätswechsel (insgesamt) | Polarity reversals (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.327` | `se_polarity_changes_today` | Polaritätswechsel (heute) | Polarity reversals (today) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.328` | `se_refresh_cycles_total` | Salzelektrolyse Refresh-Zyklen (insgesamt) | Salt electrolysis refresh cycles (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.329` | `se_refresh_cycles_today` | Salzelektrolyse Refresh-Zyklen (heute) | Salt electrolysis refresh cycles (today) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.330` | `se_refresh_cycles_failed_total` | Fehlgeschlagene Refresh-Zyklen (insgesamt) | Failed refresh cycles (total) | Firmware | sensor |  | 0 … 999999 | 0 | – | – | ja | salt |
| `4.331` | `se_refresh_on_time_in_ms` | Zyklus-Einschaltdauer | Cycle on time | Firmware | number | ms | 10 … 10000 | 20 | ja | – | ja | salt |
| `4.332` | `se_refresh_off_time_in_ms` | Zyklus-Ausschaltdauer | Cycle off time | Firmware | number | ms | 10 … 10000 | 20 | ja | – | ja | salt |
| `4.333` | `se_refresh_cycles` | Anzahl der Zyklen | Number of cycles | Firmware | number |  | 1 … 10 | 3 | ja | – | ja | salt |
| `4.334` | `se_refresh_target_state` | Sollzustand (0=AUS / 1=EIN) | Target state (0=OFF / 1=ON) | Firmware | number |  | 0 … 1 | 0 | ja | – | ja | salt |
| `4.335` | `ram_cl_dos_time_today_in_s` | Chlor-Dosierzeit heute | Chlorine dosing time today | Firmware | sensor | s | 0 … 999999 | 0 | – | – | ja | cl-ph |
| `4.336` | `cl_max_daily_dos_in_l_dec1` | Max. Chlordosierung pro Tag | Max. chlorine dosing per day | Firmware | number | l | 0.0 … 99.9 | 8.0 | ja | – | ja | cl-ph |
| `4.337` | `cl_max_daily_dos_in_l_per_m3_dec2` | Max. Chlordosierung pro Tag (l/m³) | Max. chlorine dosing per day (l/m³) | Firmware | sensor | l/m³ | 0.0 … 9999.99 | 0.02 | – | – | ja | cl-ph |
| `4.338` | `cl_max_daily_dos_in_mg_per_l_dec2` | Max. Chlordosierung pro Tag (aktives Chlor) | Max. chlorine dosing per day (active chlorine) | Firmware | sensor | mg/l | 0.0 … 9999.99 | 0.28 | – | – | ja | cl-ph |
| `4.339` | `cl_dos_today_in_l_dec1` | Chlordosiermenge heute | Chlorine amount dosed today | Firmware | sensor | l | 0.0 … 99999.9 | 0.0 | – | – | ja | cl-ph |
| `4.340` | `ram_ph_dos_time_today_in_s` | pH-Dosierzeit heute | pH dosing time today | Firmware | sensor | s | 0 … 999999 | 0 | – | – | ja | beide |
| `4.341` | `ph_max_daily_dos_in_l_dec1` | Max. pH-Dosierung pro Tag | Max. pH dosing per day | Firmware | number | l | 0.0 … 99.9 | 4.0 | ja | – | ja | beide |
| `4.342` | `ph_max_daily_dos_in_l_per_m3_dec2` | Max. pH-Dosierung pro Tag (l/m³) | Max. pH dosing per day (l/m³) | Firmware | sensor | l/m³ | 0.0 … 9999.99 | 0.01 | – | – | ja | beide |
| `4.343` | `ph_dos_today_in_l_dec1` | pH-Dosiermenge heute | pH amount dosed today | Firmware | sensor | l | 0.0 … 99999.9 | 0.0 | – | – | ja | beide |
| `4.344` | `mv_out_of_range_lower_limit` | Redox Messbereichsfehler: Untergrenze | Redox range error: lower limit | Firmware | number | mV | 0 … 500 | 100 | ja | – | ja | beide |
| `4.345` | `mv_out_of_range_delay_in_s` | Redox Messbereichsfehler: Verzögerung | Redox range error: delay | Firmware | number | s | 0 … 300 | 60 | ja | – | ja | beide |
| `4.346` | `ph_out_of_range_lower_limit_dec1` | pH Messbereichsfehler: Untergrenze | pH range error: lower limit | Firmware | number | pH | 0.0 … 6.0 | 5.0 | ja | – | ja | beide |
| `4.347` | `ph_out_of_range_upper_limit_dec1` | pH Messbereichsfehler: Obergrenze | pH range error: upper limit | Firmware | number | pH | 8.0 … 9.9 | 9.0 | ja | – | ja | beide |
| `4.348` | `ph_out_of_range_delay_in_s` | pH Messbereichsfehler: Verzögerung | pH range error: delay | Firmware | number | s | 0 … 300 | 60 | ja | – | ja | beide |
| `4.349` | `se_polarity_cycle_test` | Polaritätswechsel Testzyklus | Polarity reversal test cycle | abgeleitet | number | min | 0 … 480 | 0 | ja | – | ja | salt |
| `4.350` | `se_refresh_retries` | Wiederholungsversuche für Refresh-Zyklen | Retries for refresh cycles | Firmware | number |  | 1 … 10 | 3 | ja | – | ja | salt |
| `4.351` | `se_relay_fault_detection_delay_in_s` | Verzögerung vor Fehlererkennung | Delay before fault detection | Firmware | number | s | 10 … 120 | 10 | ja | – | ja | salt |
| `4.352` | `se_verify_delay_after_switching_in_s` | Verifizierungsverzögerung nach Relaisumschaltung | Verification delay after relay switching | Firmware | number | s | 1 … 10 | 3 | ja | – | ja | salt |
| `4.353` | `se_verify_delay_after_refresh_in_s` | Verifizierungsverzögerung nach Refresh-Zyklen | Verification delay after refresh cycles | Firmware | number | s | 1 … 60 | 5 | ja | – | ja | salt |
| `5.2` | `language` | Menüsprache | Menu language | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.3` | `ph_dos_amount` | pH Dosiermenge anpassen | Adjust pH dosing amount | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.4` | `ph_increase_dosing` | Dosiermenge erhöhen | Increase dosing amount | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.5` | `se_production_level` | Produktionsleistung anpassen | Adjust production rate | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.6` | `se_increase_production` | Produktionsleistung erhöhen | Increase production rate | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.7` | `default_set` | Regionale Standard-Einstellungen für | Regional default settings for | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.8` | `ph_dos_dir` | Produkt für pH-Dosierung | Product for pH dosing | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.9` | `alarm_sound` | Signalton bei Meldungen | Sound for messages | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.10` | `controller_type` | Gerätetyp (temporär für Demo) | Device type (temporary for demo) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.11` | `use_flow_in_bnc` | Paddelschalter am Eingang FLOW (BNC) | Paddle switch at FLOW input (BNC) | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.12` | `level_ph_in` | Niveau-Überwachung pH | Level monitoring pH | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.13` | `level_mv_in` | Niveau-Überwachung Chlor | Level monitoring chlorine | Firmware | select |  |  |  | ja | – | ja | cl-ph |
| `5.14` | `welcome_y_n` | Erstinbetriebnahme: Begrüßung anzeigen | Initial setup: show welcome | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.15` | `redox_adjusted` | Redox-Sollwert eingestellt? | Redox setpoint adjusted? | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.16` | `demo_mode` | Messwert-Simulation | Simulate measurement | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.17` | `se_polarity` | Polarität (Vorgabe) | Polarity (preset) | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.18` | `add_cl_method` | Methode der Chlorzugabe | Chlorine addition method | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.19` | `sw_loading_type` | Software-Update Variante | Software update variant | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.20` | `opmode` | Automatik-Betrieb | Automatic operation | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.21` | `se_manual_continuous` | Zeitbegrenzte Produktion: Dauerbetrieb | Time-limited production: continuous | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.22` | `ph_status` | pH-Status | pH status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.23` | `ph_status_display` | pH-Status (Anzeige) | pH status (display) | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.24` | `ph_dos_dir_24` | Dosierrichtung pH aktuell | Current pH dosing direction | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.25` | `se_status` | Salzelektrolyse-Status | Electrolysis status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.26` | `mv_status_display` | Redox-Status (Anzeige) | Redox status (display) | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.27` | `system_status` | System-Status | System status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.28` | `flow_in_230` | 230V~ Signal von der Filterpumpe | 230 V~ signal from the filter pump | Firmware | sensor |  |  |  | – | – | – | unbestimmt |
| `5.29` | `flow_pump_status` | Filterpumpe Status | Filter pump status | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.30` | `level_ph_in_30` | Niveau-Eingang pH (BNC) | Level input pH (BNC) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.31` | `level_mv_in_31` | Niveau-Eingang Chlor (BNC) | Level input chlorine (BNC) | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.32` | `salt_status` | Salz-Status | Salt status | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.33` | `t_status` | Temp.-Status | Temp. status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.34` | `se_mode` | Polarität (Betriebsart) | Polarity (mode) | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.35` | `se_cell_type` | Zellentyp erkannt | Cell type detected | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.36` | `pool_cover_contact` | Rollladen-Kontakt (BNC) | Pool cover contact (BNC) | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.37` | `gas_sensor` | Gas-Sensor | Gas sensor | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.38` | `se_on_off` | Salzelektrolyse aktiv | Electrolysis active | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.39` | `mv_dos_dir` | Dosierrichtung mV | Dosing direction mV | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.40` | `se_on_off_40` | Salzelektrolyse EIN/AUS | Salt electrolysis ON/OFF | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.41` | `se_opmode` | Salzelektrolyse Betriebsart | Salt electrolysis operating mode | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.42` | `ph_on_off` | Automatische pH-Dosierung EIN/AUS | Automatic pH dosing ON/OFF | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.43` | `se_cell_type_43` | Zellentyp (Vorgabe) | Cell type (preset) | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.44` | `se_polarity_44` | Polarität aktuell | Current polarity | Firmware | sensor |  |  |  | – | – | ja | salt |
| `5.45` | `ph_status_info` | pH-Hinweis | pH notice | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.46` | `se_status_info` | Salzelektrolyse-Hinweis | Electrolysis notice | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.47` | `sys_status` | System-Status (Gesamt) | System status (overall) | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.48` | `sys_status_info` | System-Hinweis | System notice | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.49` | `se_auto_plus_days` | Wochentag für plus+ Zyklus | Weekday for plus+ cycle | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.50` | `se_stop_if_temp_low` | Elektrolyse stoppen bei geringer Temperatur | Stop electrolysis at low temperature | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.51` | `se_stop_if_salt_low` | Elektrolyse stoppen bei wenig Salz | Stop electrolysis at low salt level | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.52` | `show_circulation` | Filterpumpe ein/aus anzeigen | Show filter pump on/off | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.53` | `show_alarms` | Alarm anzeigen | Show alarms | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.54` | `show_calibrations` | Kalibrierungen anzeigen | Display calibrations | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.55` | `show_settings` | Benutzereingaben anzeigen (Einstellungen) | Show user inputs (settings) | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.56` | `show_others` | Sonstige Events anzeigen | Show other events | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.57` | `simulate_message` | Simuliere Safe Mode / Stop Meldungen | Simulate Safe Mode / stop messages | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.58` | `run_ph_pump` | pH-Pumpe für eine Minute einschalten | Switch on pH pump for one minute | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.59` | `ph_pause_runtime` | pH-Dosierung pausieren für | Pause pH dosing for | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.60` | `se_pause_runtime` | Salzelektrolyse pausieren für | Pause salt electrolysis for | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.61` | `also_pause_ph` | pH-Dosierung ebenfalls pausieren | Also pause pH dosing | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.62` | `also_pause_se` | Salzelektrolyse ebenfalls pausieren | Also pause salt electrolysis | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.63` | `se_boost_runtime` | Dauer des BOOST Modes | Duration of BOOST mode | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.64` | `toggle_guest_guest` | Umschalten Gast → Gast | Switch Guest → Guest | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.65` | `toggle_guest_service` | Umschalten Gast → Service | Switch Guest → Service | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.66` | `guest_guest_66` | Automatische Abmeldung Gast → Gast | Automatic logout guest → guest | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.67` | `guest_user_67` | Automatische Abmeldung Gast → Benutzer | Automatic logout guest → user | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.68` | `user_user_68` | Automatische Abmeldung Benutzer → Benutzer | Automatic logout user → user | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.69` | `user_service_69` | Automatische Abmeldung Benutzer → Service | Automatic logout user → service | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.70` | `customer_iel_70` | Automatische Abmeldung Kunde und IEL | Automatic logout customer and IEL | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.71` | `guest_71` | Abmeldung Gast aktiv | Guest logout active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.72` | `user_72` | Abmeldung Benutzer aktiv | User logout active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.73` | `ph_value_status` | pH-Messwert: Bewertung | pH reading: rating | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.74` | `se_value_status` | Redox-Messwert: Bewertung (Salz) | Redox reading: rating (salt) | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.75` | `t_value_status` | Temperatur: Bewertung | Temperature: rating | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.76` | `salt_value_status` | Salzgehalt: Bewertung | Salt level: rating | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.77` | `standby_info` | Hinweis im Ruhebildschirm | Standby screen notice | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.78` | `ph_opmode_icon` | pH-Dosierung: Symbol | pH dosing: icon | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.79` | `ph_pump_status` | pH-Pumpe Status | pH pump status | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.80` | `ph_minus_canister_status` | pH-Minus Kanister | pH-Minus canister | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.81` | `se_opmode_81` | Salzelektrolyse: aktueller Betrieb | Electrolysis: current operation | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.82` | `se_polarity_status` | Polarität Status | Polarity status | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.83` | `cover_status` | Abdeckung Status | Cover status | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.84` | `t_low_status` | Temperatur-Warnung | Temperature warning | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.85` | `se_const` | Konstante Produktion aktiv | Constant production active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.86` | `run_init` | Erstinbetriebnahme beim nächsten Start | Initial setup at next start | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.87` | `run_endtest_manual` | Endtest (manuell) beim Systemstart | End test (manual) at system start | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.88` | `run_endtest_auto` | Endtest (Auto) beim Systemstart | End test (auto) at system start | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.89` | `run_se` | Salzelektrolyse einschalten | Switch on salt electrolysis | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.90` | `context_menu_login` | Login für Kontext-Menüs | Login for context menus | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.91` | `auto_login` | Auto-Login aktivieren | Enable auto login | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.92` | `sys_overview` | System-Übersicht | System overview | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.93` | `cover_switch` | Rollladenschalter | Pool cover switch | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.94` | `se_safety` | Bei Redox-Problem | On redox problem | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.95` | `ph_safety` | Bei pH-Problem | On pH problem | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.96` | `mv_setpoint_max_time` | Überwachung Redox-Sollwert | Redox setpoint monitoring | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.97` | `mv_reaction_max_time` | Überwachung Redox-Reaktion | Redox response monitoring | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.98` | `flow_contact` | Eingang Flow / Paddelschalter (BNC) | Flow input / paddle switch (BNC) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.99` | `salt_use_add_salt_wizard` | Assistent für Salzzugabe verwenden | Use salt addition assistant | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.100` | `se_plus_cycles_per_week` | plus+ Zyklen täglich oder wöchentlich | plus+ cycles daily or weekly | Firmware | select |  |  |  | ja | – | ja | salt |
| `5.101` | `se_plus_x7` | Tägliche plus+ Zyklen | Daily plus+ cycles | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.102` | `ph_run_suction` | pH-Pumpe einschalten (zeitbegrenzt) | Switch on pH pump (time-limited) | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.103` | `ph_cal_method` | Beckenmessung oder Pufferlösung? | Pool measurement or buffer solution? | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.104` | `se_activate_boost_gui` | Boost Mode | Boost mode | abgeleitet | switch |  |  |  | ja | – | – | unbestimmt |
| `5.105` | `se_activate_manual_gui` | Zeitbegrenzte Produktion starten | Start time-limited production | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.106` | `se_activate_pause_gui` | Salzelektrolyse pausieren | Pause electrolysis | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.107` | `auto_login_level` | Auto-Login Benutzerrechte | Auto login user rights | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.108` | `ph_activate_manual_gui` | Zeitbegrenzte pH-Dosierung starten | Start time-limited pH dosing | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.109` | `ph_activate_pause_gui` | pH-Dosierung pausieren | Pause pH dosing | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.110` | `ph_manual_stop_at_setpoint` | Dosierung stoppen am Sollwert | Stop dosing at setpoint | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.111` | `se_manual_stop_at_setpoint` | Produktion stoppen, wenn Sollwert erreicht | Stop production when setpoint is reached | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.112` | `se_never_stop_plus` | plus+ Zyklen nicht stoppen (nicht empfohlen) | Do not stop plus+ cycles (not recommended) | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.113` | `se_safety_without_continue` | Bei Redox-Problem (ohne Fortsetzen) | On redox problem (without continue) | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.114` | `cl_correct` | Korrekten Chlorwert im Becken bestätigen | Confirm correct chlorine level in the pool | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.115` | `auto_summer_winter_time` | Automatischer Wechsel Sommer-/Winterzeit | Automatic daylight saving time change | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.116` | `salt_pre_warning` | Vorwarnung bei sinkendem Salzgehalt | Pre-warning when salt level is falling | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.117` | `run_se_in_overview` | SE Zyklus | SE cycle | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.118` | `ph_pump_on_off` | pH-Pumpe läuft | pH pump running | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.119` | `gui_run_init` | Erstinbetriebnahme läuft | Initial setup running | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.120` | `se_test_running` | Salzelektrolyse-Test läuft | Electrolysis test running | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.121` | `enable_endtest_auto` | Automatischer Endtest freigegeben | Automatic final test enabled | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.122` | `se_blocked` | Salzelektrolyse gesperrt | Electrolysis blocked | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.123` | `plus_cycle_active` | plus+ Zyklus aktiv | plus+ cycle active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.124` | `safe_mode_cycle_active` | Safe-Mode-Zyklus aktiv | Safe mode cycle active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.125` | `se_opmode_icon` | Salzelektrolyse: Symbol | Electrolysis: icon | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.126` | `se_safe_mode` | Salzelektrolyse im Safe Mode | Electrolysis in safe mode | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.127` | `se_safe_mode_cycle_active` | Salzelektrolyse: Safe-Mode-Zyklus aktiv | Electrolysis: safe mode cycle active | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.128` | `ph_opmode` | pH-Dosierung: aktueller Betrieb | pH dosing: current operation | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.129` | `gui_no_pin_code` | Kein PIN-Code nötig | No PIN code required | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.130` | `se_activate_boost` | BOOST Mode aktiv | BOOST mode active | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.131` | `se_activate_manual` | Zeitbegrenzte Produktion aktiv | Time-limited production active | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.132` | `se_activate_pause` | Pause Salzelektrolyse aktiv | Electrolysis pause active | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.133` | `ph_activate_manual` | Zeitbegrenzte pH-Dosierung aktiv | Time-limited pH dosing active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.134` | `ph_activate_pause` | Pause pH-Dosierung aktiv | pH dosing pause active | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.135` | `se_activate_boost_gui_2` | BOOST Mode starten (zweite Taste) | Start BOOST mode (second button) | Firmware | switch |  |  |  | ja | – | ja | salt |
| `5.136` | `se_deactivate_manual` | Zeitbegrenzte Produktion beenden | End time-limited production | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.137` | `se_deactivate_pause` | Pause Salzelektrolyse beenden | End electrolysis pause | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.138` | `ph_deactivate_manual` | Zeitbegrenzte pH-Dosierung beenden | End time-limited pH dosing | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.139` | `ph_deactivate_pause` | Pause pH-Dosierung beenden | End pH dosing pause | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.140` | `accelerated_test` | Verkürzte Zeiten zum Testen | Shortened times for testing | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.141` | `ph_blocked_by_salt` | pH-Dosierung durch Salzzugabe gesperrt | pH dosing blocked by salt addition | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.142` | `ph_blocked` | pH-Dosierung gesperrt | pH dosing blocked | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.143` | `ph_plus_canister_status` | pH-Plus Kanister | pH-Plus canister | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.144` | `se_rx_mon_status` | Redox-Überwachung Status | Redox monitoring status | abgeleitet | sensor |  |  |  | – | – | ja | salt |
| `5.145` | `adc1_delta_old_new_set` | ADC 1 Differenz alt/neu gesetzt | ADC 1 old/new delta set | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.146` | `is_summertime` | Sommerzeit aktiv | Daylight saving time active | abgeleitet | select |  |  |  | ja | – | – | unbestimmt |
| `5.147` | `hw_version` | Hardware-Version | Hardware version | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.148` | `activate_logging` | Data Logging auf USB Stick aktivieren | Enable data logging to USB stick | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.149` | `start_in_expert_mode` | Experten-Modus beim Systemstart | Expert mode at system start | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.150` | `wifi` | WLAN (WiFi) aktivieren | Enable WiFi | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.151` | `dhcp` | DHCP (automatische Konfiguration) | DHCP (automatic configuration) | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.152` | `wifi_state` | WLAN (WiFi) Status | WiFi status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.153` | `wifi_signal` | WLAN (WiFi) Signalstärke | WiFi signal strength | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.154` | `mv_on_off` | Automatische Chlor-Dosierung EIN/AUS | Automatic chlorine dosing ON/OFF | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.155` | `mv_activate_manual_gui` | Zeitbegrenzte Chlor-Dosierung starten | Start time-limited chlorine dosing | Firmware | switch |  |  |  | ja | – | ja | cl-ph |
| `5.156` | `mv_deactivate_manual` | Zeitbegrenzte Chlor-Dosierung beenden | End time-limited chlorine dosing | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.157` | `mv_activate_pause_gui` | Chlor-Dosierung pausieren | Pause chlorine dosing | Firmware | switch |  |  |  | ja | – | ja | cl-ph |
| `5.158` | `mv_deactivate_pause` | Pause Chlor-Dosierung beenden | End chlorine dosing pause | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.159` | `mv_run_suction` | Chlor-Pumpe einschalten (zeitbegrenzt) | Switch on chlorine pump (time-limited) | Firmware | switch |  |  |  | ja | – | ja | cl-ph |
| `5.160` | `mv_pause_runtime` | Chlor-Dosierung pausieren für | Pause chlorine dosing for | Firmware | select |  |  |  | ja | – | ja | cl-ph |
| `5.161` | `also_pause_mv` | Chlor-Dosierung ebenfalls pausieren | Also pause chlorine dosing | Firmware | switch |  |  |  | ja | – | ja | cl-ph |
| `5.162` | `mv_activate_manual` | Zeitbegrenzte Chlor-Dosierung aktiv | Time-limited chlorine dosing active | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.163` | `mv_activate_pause` | Pause Chlor-Dosierung aktiv | Chlorine dosing pause active | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.164` | `run_mv_pump` | Chlorpumpe für eine Minute einschalten | Switch on chlorine pump for one minute | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.165` | `mv_pump_on_off` | Chlor-Pumpe läuft | Chlorine pump running | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.166` | `mv_opmode` | Chlor-Dosierung: aktueller Betrieb | Chlorine dosing: current operation | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.167` | `mv_status` | Redox-Status | Redox status | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.168` | `mv_pump_status` | Chlor-Pumpe Status | Chlorine pump status | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.169` | `mv_canister_status` | Chlor Kanister | Chlorine canister | Firmware | sensor |  |  |  | – | – | ja | cl-ph |
| `5.170` | `mv_value_status` | Redox-Messwert: Bewertung | Redox reading: rating | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.171` | `mv_status_info` | Chlor-Hinweis | Chlorine notice | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.172` | `device_type` | Gerätetyp (Vorgabe) | Device type (preset) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.173` | `device_type_173` | Gerätetyp aktuell | Current device type | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.174` | `webportal_state` | Webportal Status | Web portal status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.175` | `mv_dos_amount` | Chlor Dosiermenge anpassen | Adjust chlorine dosing amount | Firmware | select |  |  |  | ja | – | ja | cl-ph |
| `5.176` | `temp_sensor` | Temperatur-Sensor | Temperature sensor | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.177` | `mv_opmode_icon` | Chlor-Dosierung: Symbol | Chlorine dosing: icon | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.178` | `detected_device_type` | Erkannter Gerätetyp | Detected device type | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.179` | `mv_blocked` | Chlor-Dosierung gesperrt | Chlorine dosing blocked | abgeleitet | sensor |  |  |  | – | – | ja | cl-ph |
| `5.180` | `last_detected_device_type` | Zuletzt erkannter Gerätetyp | Last detected device type | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.181` | `resend_all_topics` | Alle Themen erneut senden | Resend all topics | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.182` | `use_flow_in_230v` | 230V~ Signal von der Filterpumpe verwenden | Use 230 V~ signal from the filter pump | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.183` | `device_6_l_per_h` | Gerät hat 6-l/h-Pumpen | Device has 6 l/h pumps | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.184` | `vsp_opmode` | Filterpumpe Betriebsart (variabel, mit Temperatur) | Filter pump mode (variable, with temperature) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.185` | `heating_opmode` | Heizung Betriebsart | Heating mode | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.186` | `out1_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 1) | Operating mode (auto\|on\|off) (Output 1) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.187` | `out2_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 2) | Operating mode (auto\|on\|off) (Output 2) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.188` | `out3_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 3) | Operating mode (auto\|on\|off) (Output 3) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.189` | `out4_opmode` | Betriebsart (auto\|ein\|aus) (Ausgang 4) | Operating mode (auto\|on\|off) (Output 4) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.190` | `vsp_used` | Variable Filterpumpe in Verwendung | Variable filter pump in use | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.191` | `heating_used` | Heizung in Verwendung | Heating in use | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.192` | `out1_used` | Ausgang 1 in Verwendung | Output 1 in use | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.193` | `out2_used` | Ausgang 2 in Verwendung | Output 2 in use | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.194` | `out3_used` | Ausgang 3 in Verwendung | Output 3 in use | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.195` | `out4_used` | Ausgang 4 in Verwendung | Output 4 in use | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.196` | `vsp_speed` | Filterpumpe Geschwindigkeit | Filter pump speed | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.197` | `vsp_on_off` | Filterpumpe Schaltzustand | Filter pump output state | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.198` | `heating_on_off` | Heizung Schaltzustand | Heating output state | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.199` | `out1_on_off` | Ausgang 1 Schaltzustand | Output 1 state | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.200` | `out2_on_off` | Ausgang 2 Schaltzustand | Output 2 state | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.201` | `out3_on_off` | Ausgang 3 Schaltzustand | Output 3 state | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.202` | `out4_on_off` | Ausgang 4 Schaltzustand | Output 4 state | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.203` | `fm_connection_status` | Steuerbox Verbindung | Control box connection | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.204` | `water_treatment_status` | Wasserpflege-Status | Water care status | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.205` | `fm_connect_mode` | Smart&Easy Control Module verbinden | Connect Smart&Easy Control Module | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.206` | `pump_clock_timer1_active` | Filterpumpe Zeitschaltuhr 1: aktiv | Filter pump timer 1: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.207` | `pump_clock_timer1_speed` | Filterpumpe Zeitschaltuhr 1: Geschwindigkeit | Filter pump timer 1: speed | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.208` | `pump_clock_timer2_active` | Filterpumpe Zeitschaltuhr 2: aktiv | Filter pump timer 2: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.209` | `pump_clock_timer2_speed` | Filterpumpe Zeitschaltuhr 2: Geschwindigkeit | Filter pump timer 2: speed | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.210` | `pump_clock_timer3_active` | Filterpumpe Zeitschaltuhr 3: aktiv | Filter pump timer 3: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.211` | `pump_clock_timer3_speed` | Filterpumpe Zeitschaltuhr 3: Geschwindigkeit | Filter pump timer 3: speed | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.212` | `out1_clock_timer1_active` | Ausgang 1 Zeitschaltuhr 1: aktiv | Output 1 timer 1: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.213` | `out1_clock_timer2_active` | Ausgang 1 Zeitschaltuhr 2: aktiv | Output 1 timer 2: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.214` | `out1_clock_timer3_active` | Ausgang 1 Zeitschaltuhr 3: aktiv | Output 1 timer 3: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.215` | `use_vsp` | Verwende variable Filterpumpe | Use variable speed filter pump | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.216` | `vsp_extend_runtime_to_t_div_2` | Laufzeitverlängerung bei hohen Temp. | Runtime extension at high temp. | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.217` | `out1_function` | Ausgang 1 Funktion | Output 1 function | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.218` | `out2_function` | Ausgang 2 Funktion | Output 2 function | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.219` | `out3_function` | Ausgang 3 Funktion | Output 3 function | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.220` | `out4_function` | Ausgang 4 Funktion | Output 4 function | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.221` | `rtc_utc_offset_valid` | UTC-Versatz der Uhr gültig | Clock UTC offset valid | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.222` | `out2_clock_timer1_active` | Ausgang 2 Zeitschaltuhr 1: aktiv | Output 2 timer 1: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.223` | `out2_clock_timer2_active` | Ausgang 2 Zeitschaltuhr 2: aktiv | Output 2 timer 2: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.224` | `out2_clock_timer3_active` | Ausgang 2 Zeitschaltuhr 3: aktiv | Output 2 timer 3: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.225` | `out3_clock_timer1_active` | Ausgang 3 Zeitschaltuhr 1: aktiv | Output 3 timer 1: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.226` | `out3_clock_timer2_active` | Ausgang 3 Zeitschaltuhr 2: aktiv | Output 3 timer 2: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.227` | `out3_clock_timer3_active` | Ausgang 3 Zeitschaltuhr 3: aktiv | Output 3 timer 3: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.228` | `out4_clock_timer1_active` | Ausgang 4 Zeitschaltuhr 1: aktiv | Output 4 timer 1: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.229` | `out4_clock_timer2_active` | Ausgang 4 Zeitschaltuhr 2: aktiv | Output 4 timer 2: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.230` | `out4_clock_timer3_active` | Ausgang 4 Zeitschaltuhr 3: aktiv | Output 4 timer 3: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.231` | `out1_block_if_no_flow` | Ausgang 1 ohne Durchfluss sperren | Output 1 block without flow | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.232` | `out2_block_if_no_flow` | Ausgang 2 ohne Durchfluss sperren | Output 2 block without flow | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.233` | `out3_block_if_no_flow` | Ausgang 3 ohne Durchfluss sperren | Output 3 block without flow | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.234` | `out4_block_if_no_flow` | Ausgang 4 ohne Durchfluss sperren | Output 4 block without flow | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.235` | `out1_next_light_program` | Ausgang 1 Farbwechsel | Output 1 change color | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.236` | `out2_next_light_program` | Ausgang 2 Farbwechsel | Output 2 change color | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.237` | `out3_next_light_program` | Ausgang 3 Farbwechsel | Output 3 change color | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.238` | `out4_next_light_program` | Ausgang 4 Farbwechsel | Output 4 change color | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.239` | `sw_update_required` | Software-Update erforderlich | Software update required | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.240` | `touch_beep_on_off` | Touch-Beep | Touch beep | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.241` | `ntp_sync_on_off` | Uhrzeit-Synchronisation mit dem Web | Time synchronization with the web | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.242` | `fm_connection_quality` | Steuerbox Verbindungsqualität | Control box connection quality | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.243` | `heating_at_vsp_low` | Heizen bei Pumpengeschwindigkeit "low" | Heating at pump speed "low" | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.244` | `heating_at_vsp_med` | Heizen bei Pumpengeschwindigkeit "med" | Heating at pump speed "med" | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.245` | `heating_at_vsp_high` | Heizen bei Pumpengeschwindigkeit "high" | Heating at pump speed "high" | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.246` | `dosing_at_vsp_low` | Dosierung bei Pumpengeschwindigkeit "low" | Dosing at pump speed "low" | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.247` | `dosing_at_vsp_med` | Dosierung bei Pumpengeschwindigkeit "med" | Dosing at pump speed "med" | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.248` | `dosing_at_vsp_high` | Dosierung bei Pumpengeschwindigkeit "high" | Dosing at pump speed "high" | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.249` | `pump_speed_smart_mode` | Geschwindigkeit im Smart Mode | Speed in Smart mode | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.250` | `pump_speed_winter_mode` | Geschwindigkeit im Winter Mode | Speed in Winter mode | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.251` | `pump_speed_frost_protection` | Geschwindigkeit im Frostschutz-Betrieb | Speed in frost protection mode | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.252` | `pump_use_frost_protection` | Frostüberwachung aktivieren | Enable frost monitoring | Firmware | switch |  |  |  | ja | – | – | unbestimmt |
| `5.253` | `box_configuration` | Konfiguration wählen | Select configuration | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.254` | `pump_force_on_in_boost_mode` | Filterpumpe EIN im BOOST Mode erzwingen | Force filter pump ON in BOOST mode | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.255` | `keep_fm_config` | Bestehende Konfiguration erhalten | Keep existing configuration | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.256` | `on_off_filter_pump_opmode` | Filterpumpe Betriebsart (ein/aus, mit Temperatur) | Filter pump mode (on/off, with temperature) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.257` | `control_box_used` | Ich verwende eine Smart&Easy Box | I use a Smart&Easy box | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.258` | `pool_light_with_programs_used` | Licht: Programmwechsel per Stromunterbrechung | Light: program change by power interruption | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.259` | `last_home_screen` | Zuletzt gezeigte Startseite | Last home screen shown | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `5.260` | `fm_connection_status_detailed` | Steuerbox Verbindung (genau) | Control box connection (detailed) | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.261` | `out1_function_no_heating` | Ausgang 1 Funktion (ohne Heizung) | Output 1 function (without heating) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.262` | `out2_function_no_heating` | Ausgang 2 Funktion (ohne Heizung) | Output 2 function (without heating) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.263` | `out3_function_no_heating` | Ausgang 3 Funktion (ohne Heizung) | Output 3 function (without heating) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.264` | `out4_function_no_heating` | Ausgang 4 Funktion (ohne Heizung) | Output 4 function (without heating) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.265` | `fm_supported` | Durchflussmessung unterstützt | Flow measurement supported | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.266` | `fm_used` | Durchflussmessung genutzt | Flow measurement in use | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.267` | `heating_clock_timer1_active` | Heizung Sperrzeit 1: aktiv | Heating lockout 1: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.268` | `heating_clock_timer2_active` | Heizung Sperrzeit 2: aktiv | Heating lockout 2: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.269` | `heating_clock_timer3_active` | Heizung Sperrzeit 3: aktiv | Heating lockout 3: active | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.270` | `pump_speed_boost` | Geschwindigkeit im BOOST Mode | Speed in BOOST mode | Firmware | select |  |  |  | ja | – | – | unbestimmt |
| `5.271` | `vsp_opmode_no_temp` | Filterpumpe Betriebsart (variabel, ohne Temperatur) | Filter pump mode (variable, without temperature) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.272` | `on_off_filter_pump_opmode_no_temp` | Filterpumpe Betriebsart (ein/aus, ohne Temperatur) | Filter pump mode (on/off, without temperature) | Firmware | select |  |  |  | ja | – | ja | beide |
| `5.273` | `heating_at_pump_off_flow_on` | Heizen bei Pumpe AUS & Flow Signal AN | Heating with pump OFF & flow signal ON | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.274` | `dosing_at_pump_off_flow_on` | Dosierung bei Pumpe AUS & Flow Signal AN | Dosing with pump OFF & flow signal ON | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.275` | `flow_in_status` | Durchfluss-Erkennung | Flow detection | abgeleitet | sensor |  |  |  | – | – | ja | beide |
| `5.276` | `rtc_cal_pending` | Uhr neu kalibrieren | Recalibrate clock | Firmware | switch |  |  |  | ja | – | ja | beide |
| `5.277` | `esp_variant` | ESP32 Version | ESP32 version | Firmware | sensor |  |  |  | – | – | ja | beide |
| `5.278` | `run_relay_stress_test` | Relais-Dauertest starten | Run relay stress test | abgeleitet | switch |  |  |  | ja | – | ja | beide |
| `5.279` | `simulate_relay_fault` | Relaisfehler simulieren | Simulate relay fault | abgeleitet | select |  |  |  | ja | – | ja | beide |
| `8.5` | `message_5` | Filterpumpe aus (kein Signal vom Paddelschalter) | Filter pump off (no signal from the paddle switch) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.6` | `message_6` | Filterpumpe aus (kein 230V~ Signal von der Filterpumpe) | Filter pump off (no 230 V~ signal from the filter pump) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.7` | `message_7` | Start-Verzögerung | Start delay | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.8` | `message_8` | Gas in der Zelle erkannt ! Salz-Elektrolyse gestoppt ! | Gas detected in the cell! Salt electrolysis stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.9` | `message_9` | Redoxwert zu gering über mehrere Tage ! Salz-Elektrolyse läuft im Safe Mode ! | Redox value too low for several days! Salt electrolysis running in Safe Mode! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.10` | `message_10` | Redoxwert zu gering über mehrere Tage ! Salz-Elektrolyse gestoppt ! | Redox value too low for several days! Salt electrolysis stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.11` | `message_11` | Redoxwert zu gering über mehrere Tage | Redox value too low for several days | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.12` | `message_12` | Redoxwert erhöht sich nicht wie erwartet ! Salz-Elektrolyse läuft im Safe Mode ! | Redox value not rising as expected! Salt electrolysis running in Safe Mode! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.13` | `message_13` | Redoxwert erhöht sich nicht wie erwartet ! Salz-Elektrolyse gestoppt ! | Redox value not rising as expected! Salt electrolysis stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.14` | `message_14` | Redoxwert erhöht sich nicht wie erwartet | Redox value not rising as expected | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.15` | `message_15` | pH-Wert reagiert nicht wie erwartet ! pH-Dosierung gestoppt ! | pH value not responding as expected! pH dosing stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.16` | `message_16` | Redox-Wert reagiert nicht wie erwartet ! Chlor-Dosierung gestoppt ! | Redox value not responding as expected! Chlorine dosing stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.17` | `message_17` | pH-Minus Kanister Meldung | pH-Minus canister message | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.18` | `message_18` | pH-Plus Kanister Meldung | pH-Plus canister message | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.19` | `message_19` | Salz-Gehalt zu gering ! Salz-Elektrolyse gestoppt ! | Salt level too low! Salt electrolysis stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.20` | `message_20` | Salz-Gehalt zu gering ! Zellenschutz-Betrieb (geringe Produktion) ! | Salt level too low! Cell protection mode (low production)! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.21` | `message_21` | Salzgehalt unter dem bevorzugten Wert | Salt level below the preferred value | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.22` | `message_22` | Produktionsleistung der Salz-Elektrolyse zu gering | Salt electrolysis production too low | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.23` | `message_23` | pH-Messwert zu hoch | pH value too high | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.24` | `message_24` | pH-Messwert zu niedrig | pH value too low | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.25` | `message_25` | Wassertemperatur zu gering Salz-Elektrolyse gestoppt | Water temperature too low, salt electrolysis stopped | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.26` | `message_26` | Wassertemperatur gering Salz-Elektrolyse gestoppt | Water temperature low, salt electrolysis stopped | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.27` | `message_27` | Wassertemperatur zu gering Zellenschutz-Betrieb (geringe Produktion) | Water temperature too low, cell protection mode (low production) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.28` | `message_28` | Redox-Messwert zu hoch | Redox value too high | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.29` | `message_29` | Redox-Messwert zu gering | Redox value too low | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.30` | `message_30` | Kein Zellenstrom | No cell current | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.31` | `message_31` | Tägliche Filter-Laufzeit möglicherweise zu kurz | Daily filter runtime may be too short | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.32` | `message_32` | Chlor Kanister Meldung | Chlorine canister message | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.33` | `message_33` | Alles in Ordnung. Genießen Sie Ihren Pool! | Everything is fine. Enjoy your pool! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.37` | `message_37` | Verbindung zum Control Module verloren | Connection to the Control Module lost | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.38` | `message_38` | Verbindung zum Control Module instabil | Connection to the Control Module unstable | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.39` | `message_39` | Software Update erforderlich (message 39) | Software update required (message 39) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.40` | `message_40` | Fehler im Salzelektrolysesystem (0x01R) | Fault in the salt electrolysis system (0x01R) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.41` | `message_41` | Salzelektrolyse: keine Produktion | Salt electrolysis: no production | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.42` | `message_42` | Fehler im Salzelektrolysesystem (0x02V) | Fault in the salt electrolysis system (0x02V) | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.43` | `message_43` | Tägliche pH-Dosierungsgrenze erreicht ! pH-Dosierung gestoppt ! | Daily pH dosing limit reached! pH dosing stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.44` | `message_44` | Tägliche Chlordosierungsgrenze erreicht! Chlordosierung gestoppt ! | Daily chlorine dosing limit reached! Chlorine dosing stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.45` | `message_45` | pH-Wert außerhalb des Bereichs ! pH-Dosierung und Desinfektion gestoppt ! | pH value out of range! pH dosing and disinfection stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.46` | `message_46` | Redox (mV) Messwert außerhalb des Bereichs ! Chlordosierung gestoppt ! | Redox (mV) reading out of range! Chlorine dosing stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `8.47` | `message_47` | Redox (mV) Messwert außerhalb des Bereichs ! Salz-Elektrolyse gestoppt ! | Redox (mV) reading out of range! Salt electrolysis stopped! | Firmware | binary_sensor |  |  |  | – | ja | ja | both |
| `9` | `message_current` | Aktuelle Meldung | Current message | Firmware | sensor |  |  |  | – | ja | ja | both |
| `10` | `message_count` | Anzahl aktiver Meldungen | Active messages | Firmware | sensor |  |  |  | – | ja | ja | both |
