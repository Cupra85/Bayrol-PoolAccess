# Datenpunkte – PoolManager

Gemeinsamer Datenpunkt-Katalog der PoolManager-Plattform (5. Generation) für
**PoolManager 5**, **PoolManager PRO**, **Analyt 2** und **Analyt 3** — alle laufen
auf derselben Firmware.

Firmwarestand der Tabelle: **v9.2.0 (260404)**. Insgesamt **2736** Datenpunkte.

Spalte *gesendet*: der Datenpunkt steht in der Senderliste der Firmware. Spalte *geprüft*: an einem realen Gerät bestätigt.

Beschriftungen: **2510** aus der Gerätefirmware, **226** aus dem internen Bezeichner gebildet (Spalte *Name*).

| Thema | Schlüssel | Bezeichnung (de) | Bezeichnung (en) | Name | Plattform | Einheit | Bereich | Werkswert | schreibbar | gesendet | geprüft | Variante |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `4.3001` | `ph_setpoint` | Sollwert pH | Setpoint pH | Firmware | number | pH | 6.0 … 8.5 | 7.2 | ja | ja | ja | both |
| `4.3002` | `ph_lower_al` | Untere Alarmgrenze pH | Lower Alarm threshold pH | Firmware | number | pH | 0.0 … 8.5 | 6.8 | ja | ja | ja | both |
| `4.3003` | `ph_upper_al` | Obere Alarmgrenze pH | Upper Alarm threshold pH | Firmware | number | pH | 6.0 … 9.99 | 7.6 | ja | ja | ja | both |
| `4.3004` | `ph_max_dostime` | Intervall Dosierüberwachung pH (ph max dostime) | Interval dosing monitoring pH (ph max dostime) | Firmware | number | min | 0 … 999 | 120 | ja | – | – | both |
| `4.3005` | `ph_cal_int` | Kalibrier-Intervall pH | Calibration Interval pH | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3006` | `ph_p_range` | p-Bereich pH (#) | Proportional range pH (#) | Firmware | number | % | 0.0 … 99.9 | 15.0 | ja | – | – | both |
| `4.3007` | `ph_range` | Messbereich pH | Measurement Range pH | Firmware | sensor | pH | 10.0 … 10.0 | 10.0 | ja | – | – | both |
| `4.3008` | `ph_deadzone` | Totzone pH | Dead Zone pH | Firmware | number | pH | 0.0 … 0.99 | 0.0 | ja | – | – | both |
| `4.3009` | `ph_basic_dos` | Grunddosierung pH | Basic Dosing pH | Firmware | number | % | 0 … 50 | 0 | ja | – | – | both |
| `4.3010` | `ph_cycle_time` | Dosierzyklus pH | Dosing cycle pH | Firmware | number | s | 10 … 600 | 60 | ja | – | – | both |
| `4.3011` | `ph_min_on_time` | Mindest-Einschaltzeit pH | Minimum On time pH | Firmware | number | s | 0.0 … 60.0 | 3.0 | ja | – | – | both |
| `4.3012` | `ph_cal_value` | Kalibrier-Wert pH | Calibration value pH | Firmware | number | pH | 0.0 … 9.99 | 7.0 | ja | – | – | both |
| `4.3013` | `ph_upper_cal_value` | 1. Kalibrier-Wert pH | 1st Calibration value pH | Firmware | number | pH | 0.0 … 9.99 | 9.0 | ja | – | – | both |
| `4.3014` | `ph_lower_cal_value` | 2. Kalibrier-Wert pH | 2nd Calibration value pH | Firmware | number | pH | 0.0 … 9.99 | 7.0 | ja | – | – | both |
| `4.3015` | `ph_slope` | Elektrodensteilheit pH | pH Electrode slope | Firmware | number | mV/pH | 45.0 … 70.0 | 59.6 | ja | – | – | both |
| `4.3016` | `ph_offset` | Nullpunkt-Verschiebung pH | Offset pH | Firmware | number | pH | -1.0 … 1.0 | 0.0 | ja | – | – | both |
| `4.3017` | `cl_setpoint` | Sollwert Chlor | Setpoint Chlorine | Firmware | number | mg/l | 0.0 … 9.99 | 0.65 | ja | ja | ja | both |
| `4.3018` | `cl_lower_al` | Untere Alarmgrenze Chlor | Lower Alarm threshold Chlorine | Firmware | number | mg/l | 0.0 … 9.99 | 0.4 | ja | ja | ja | both |
| `4.3019` | `cl_upper_al` | Obere Alarmgrenze Chlor | Upper Alarm threshold Chlorine | Firmware | number | mg/l | 0.0 … 9.99 | 0.8 | ja | ja | ja | both |
| `4.3020` | `cl_max_dostime` | Intervall Dosierüberwachung Chlor (cl max dostime) | Interval dosing monitoring Chlorine (cl max dostime) | Firmware | number | min | 0 … 999 | 120 | ja | – | – | both |
| `4.3021` | `cl_cal_int` | Kalibrier-Intervall Chlor | Calibration Interval Chlorine | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3022` | `cl_p_range` | p-Bereich Chlor (#) | P. range Chlorine (mV) (#) | Firmware | number | % | 0.0 … 99.9 | 7.0 | ja | – | – | both |
| `4.3023` | `cl_range` | Messbereich Chlor | Measurement Range Chlorine | Firmware | sensor | mg/l | 10.0 … 10.0 | 10.0 | ja | – | – | both |
| `4.3024` | `cl_deadzone` | Totzone Chlor | Dead Zone Cl | Firmware | number | mg/l | 0.0 … 0.99 | 0.0 | ja | – | – | both |
| `4.3025` | `cl_basic_dos` | Grunddosierung Chlor | Basic Dosing Chlorine | Firmware | number | % | 0 … 50 | 0 | ja | – | – | both |
| `4.3026` | `cl_cycle_time` | Dosierzyklus Chlor | Dosing cycle Chlorine | Firmware | number | s | 10 … 600 | 60 | ja | – | – | both |
| `4.3027` | `cl_min_on_time` | Mindest-Einschaltzeit Chlor | Minimum On time Chlorine | Firmware | number | s | 0.0 … 60.0 | 3.0 | ja | – | – | both |
| `4.3028` | `cl_cal_value` | Kalibrier-Wert Chlor (DPD 1-Messwert) | Cal. Value Cl (DPD 1 value) | Firmware | number | mg/l | 0.25 … 6.0 | 0.65 | ja | – | – | both |
| `4.3029` | `cl_upper_cal_value` | 1. Kalibrier-Wert Chlor (DPD 1) | 1st Calibration Value Chlorine (DPD 1) | Firmware | number | mg/l | 0.25 … 6.0 | 0.65 | ja | – | – | both |
| `4.3030` | `cl_lower_cal_value` | 2. Kalibrier-Wert Chlor (Nullpunkt) | 2nd Cal. Value Chlorine (zero point) | Firmware | number | mg/l | 0.0 … 6.0 | 0.0 | ja | – | – | both |
| `4.3031` | `cl_slope` | Elektrodensteilheit Chlor | Chlorine Electrode slope | Firmware | number | µA/mg/l | 1.0 … 250.0 | 50.0 | ja | – | – | both |
| `4.3032` | `cl_offset` | Nullpunkt-Verschiebung Chlor | Offset Chlorine | Firmware | number | mg/l | -1.0 … 1.0 | 0.0 | ja | – | – | both |
| `4.3033` | `br_setpoint` | Sollwert Brom | Setpoint Bromine | Firmware | number | mg/l | 0.0 … 9.99 | 0.65 | ja | ja | ja | both |
| `4.3034` | `br_lower_al` | Untere Alarmgrenze Brom | Lower Alarm threshold Bromine | Firmware | number | mg/l | 0.0 … 9.99 | 0.4 | ja | ja | ja | both |
| `4.3035` | `br_upper_al` | Obere Alarmgrenze Brom | Upper Alarm threshold Bromine | Firmware | number | mg/l | 0.0 … 9.99 | 0.8 | ja | ja | ja | both |
| `4.3036` | `br_max_dostime` | Intervall Dosierüberwachung Brom (br max dostime) | Interval dosing monitoring Bromine (br max dostime) | Firmware | number | min | 0 … 999 | 120 | ja | – | – | both |
| `4.3037` | `br_cal_int` | Kalibrier-Intervall Brom | Calibration Interval Bromine | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3038` | `br_p_range` | p-Bereich Brom (#) | P. range Bromine (mV) (#) | Firmware | number | % | 0.0 … 99.9 | 7.0 | ja | – | – | both |
| `4.3039` | `br_range` | Messbereich Brom | Measurement Range Bromine | Firmware | sensor | mg/l | 10.0 … 10.0 | 10.0 | ja | – | – | both |
| `4.3040` | `br_deadzone` | Totzone Brom | Dead Zone Bromine | Firmware | number | mg/l | 0.0 … 0.99 | 0.0 | ja | – | – | both |
| `4.3041` | `br_basic_dos` | Grunddosierung Brom | Basic Dosing Bromine | Firmware | number | % | 0 … 50 | 0 | ja | – | – | both |
| `4.3042` | `br_cycle_time` | Dosierzyklus Brom | Dosing cycle Bromine | Firmware | number | s | 10 … 600 | 60 | ja | – | – | both |
| `4.3043` | `br_min_on_time` | Mindest-Einschaltzeit Brom | Minimum On time Bromine | Firmware | number | s | 0.0 … 60.0 | 4.8 | ja | – | – | both |
| `4.3044` | `br_cal_value` | Kalibrier-Wert Brom (DPD 1-Messwert) | Cal. Value Bromine (DPD 1 value) | Firmware | number | mg/l | 0.2 … 9.99 | 0.65 | ja | – | – | both |
| `4.3045` | `br_upper_cal_value` | 1. Kalibrier-Wert Brom (DPD 1) | 1st Calibration Value Bromine (DPD 1) | Firmware | number | mg/l | 0.2 … 9.99 | 0.65 | ja | – | – | both |
| `4.3046` | `br_lower_cal_value` | 2. Kalibrier-Wert Brom (Nullpunkt) | 2nd Cal. Value Bromine (zero point) | Firmware | number | mg/l | 0.0 … 9.99 | 0.0 | ja | – | – | both |
| `4.3047` | `br_slope` | Elektrodensteilheit Brom | Bromine Electrode slope | Firmware | number | µA/mg/l | 1.0 … 250.0 | 50.0 | ja | – | – | both |
| `4.3048` | `br_offset` | Nullpunkt-Verschiebung Brom | Offset Bromine | Firmware | number | mg/l | -1.0 … 1.0 | 0.0 | ja | – | – | both |
| `4.3049` | `mv_setpoint_cl` | Redox Sollwert | Redox setpoint | Firmware | number | mV | 0 … 999 | 650 | ja | ja | ja | both |
| `4.3050` | `mv_setpoint_br` | Redox Sollwert (Brom) | Redox setpoint (bromine) | Firmware | number | mV | 0 … 999 | 650 | ja | ja | ja | both |
| `4.3051` | `mv_lower_al_cl` | Untere Alarmgrenze Redox | Lower alarm threshold redox | Firmware | number | mV | 0 … 999 | 600 | ja | ja | ja | both |
| `4.3052` | `mv_lower_al_br` | Untere Alarmgrenze Redox (Brom) | Lower alarm threshold redox (bromine) | Firmware | number | mV | 0 … 999 | 600 | ja | ja | ja | both |
| `4.3053` | `mv_upper_al_cl` | Obere Alarmgrenze Redox | Upper alarm threshold redox | Firmware | number | mV | 0 … 999 | 700 | ja | ja | ja | both |
| `4.3054` | `mv_upper_al_br` | Obere Alarmgrenze Redox (Brom) | Upper alarm threshold redox (bromine) | Firmware | number | mV | 0 … 999 | 700 | ja | ja | ja | both |
| `4.3055` | `mv_max_dostime_cl` | Intervall Dosierüberwachung mV (mv max dostime cl) | Interval dosing monitoring mV (mv max dostime cl) | Firmware | number | min | 0 … 999 | 120 | ja | – | – | both |
| `4.3056` | `mv_max_dostime_br` | Intervall Dosierüberwachung mV (mv max dostime br) | Interval dosing monitoring mV (mv max dostime br) | Firmware | number | min | 0 … 999 | 120 | ja | – | – | both |
| `4.3057` | `mv_cal_int` | Kalibrier-Intervall Redox (mV) | Calibration IntervalRedox (mV) | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3058` | `mv_p_range_cl` | p-Bereich Redox (mV) (#) (mv p range cl) | P. range Redox (mV) (#) | Firmware | number | % | 0.0 … 99.9 | 10.0 | ja | – | – | both |
| `4.3059` | `mv_p_range_br` | p-Bereich Redox (mV) (#) (mv p range br) | P. range Redox (mV) (100mV = 10%) (mv p range br) | Firmware | number | % | 0.0 … 99.9 | 8.0 | ja | – | – | both |
| `4.3060` | `mv_range` | Messbereich Redox (mV) | Measurement Range Redox (mV) | Firmware | sensor | mV | 1000 … 1000 | 1000 | ja | – | – | both |
| `4.3061` | `mv_deadzone` | Totzone Redox (mV) | Dead Zone (mV) | Firmware | number | mV | 0 … 99 | 0 | ja | – | – | both |
| `4.3062` | `mv_basic_dos` | Grunddosierung Redox (mV) | Basic Dosing Redox (mV) | Firmware | number | % | 0 … 50 | 0 | ja | – | – | both |
| `4.3063` | `mv_cycle_time_cl` | Dosierzyklus Redox (mV) (mv cycle time cl) | Dosing cycle Redox (mV) (mv cycle time cl) | Firmware | number | s | 10 … 600 | 60 | ja | – | – | both |
| `4.3064` | `mv_cycle_time_br` | Dosierzyklus Redox (mV) (mv cycle time br) | Dosing cycle Redox (mV) (mv cycle time br) | Firmware | number | s | 10 … 600 | 60 | ja | – | – | both |
| `4.3065` | `mv_min_on_time_cl` | Mindest-Einschaltzeit Redox (mV) (mv min on time cl) | Minimum On time Redox (pH) (mv min on time cl) | Firmware | number | s | 0.0 … 60.0 | 3.0 | ja | – | – | both |
| `4.3066` | `mv_min_on_time_br` | Mindest-Einschaltzeit Redox (mV) (mv min on time br) | Minimum On time Redox (pH) (mv min on time br) | Firmware | number | s | 0.0 … 60.0 | 4.8 | ja | – | – | both |
| `4.3067` | `mv_cal_value` | Kalibrier-Wert Redox (mV) | Calibration value Redox (mV) | Firmware | number | mV | 0 … 999 | 465 | ja | – | – | both |
| `4.3068` | `mv_offset` | Nullpunkt-Verschiebung Redox (mV) | Offset Redox (mV) | Firmware | number | mV | -100 … 100 | 0 | ja | – | – | both |
| `4.3069` | `t1_lower_al` | Untere Alarmgrenze T1 | Lower Alarm Threshold T1 | Firmware | number | °C | -25.0 … 50.0 | 5.0 | ja | ja | ja | both |
| `4.3070` | `t1_upper_al` | Obere Alarmgrenze T1 | Upper Alarm Threshold T1 | Firmware | number | °C | 0.0 … 99.9 | 50.0 | ja | ja | ja | both |
| `4.3071` | `t1_cal_int` | Kalibrier-Intervall Temperatur | Calibration Interval Temperature | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3072` | `t1_cal_value` | Kalibrier-Wert T1 | Calibration Value T1 | Firmware | number | °C | -25.0 … 99.9 | 25.0 | ja | – | – | both |
| `4.3073` | `t1_offset` | Nullpunkt-Verschiebung T1 | Offset T1 | Firmware | number | °C | -15.0 … 15.0 | 0.0 | ja | – | – | both |
| `4.3074` | `t2_lower_al` | Untere Alarmgrenze T2 | Lower Alarm Threshold T2 | Firmware | number | °C | -25.0 … 50.0 | 5.0 | ja | ja | ja | both |
| `4.3075` | `t2_upper_al` | Obere Alarmgrenze T2 | Upper Alarm Threshold T2 | Firmware | number | °C | 0.0 … 99.9 | 50.0 | ja | ja | ja | both |
| `4.3076` | `t2_cal_int` | Kalibrier-Intervall Temperatur T2 | Calibration Interval Temperature T2 | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3077` | `t2_cal_value` | Kalibrier-Wert T2 | Calibration Value T2 | Firmware | number | °C | -25.0 … 99.9 | 25.0 | ja | – | – | both |
| `4.3078` | `t2_offset` | Nullpunkt-Verschiebung T2 | Offset T2 | Firmware | number | °C | -15.0 … 15.0 | 0.0 | ja | – | – | both |
| `4.3079` | `t3_lower_al` | Untere Alarmgrenze T3 | Lower Alarm Threshold T3 | Firmware | number | °C | -25.0 … 50.0 | 5.0 | ja | ja | ja | both |
| `4.3080` | `t3_upper_al` | Obere Alarmgrenze T3 | Upper Alarm Threshold T3 | Firmware | number | °C | 0.0 … 99.9 | 50.0 | ja | ja | ja | both |
| `4.3081` | `t3_cal_int` | Kalibrier-Intervall Temperatur T3 | Calibration Interval Temperature T3 | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3082` | `t3_cal_value` | Kalibrier-Wert T3 | Calibration Value T3 | Firmware | number | °C | -25.0 … 99.9 | 25.0 | ja | – | – | both |
| `4.3083` | `t3_offset` | Nullpunkt-Verschiebung T3 | Offset T3 | Firmware | number | °C | -15.0 … 15.0 | 0.0 | ja | – | – | both |
| `4.3084` | `o2_amount` | Grund-Dosiermenge O2 (BayroSoft) | Basic dosing amount O2 (BayroSoft) | Firmware | number | l | 0.0 … 99.9 | 2.0 | ja | ja | ja | both |
| `4.3085` | `o2_addon_amount` | Zusatz-Dosiermenge | Additional Dosing Amount | Firmware | number | l | 0.0 … 9.9 | 0.2 | ja | – | – | both |
| `4.3086` | `o2_is_planned` | Sauerstoffdosierung geplant | Oxygen dosing planned | abgeleitet | number |  | 0 … 1000 | 0 | ja | – | – | both |
| `4.3087` | `o2_start_time` | Startzeit (o2 start time) | Start time (o2 start time) | Firmware | number | o'clock | 0 … 23 | 0 | ja | – | – | both |
| `4.3088` | `o2_end_time` | Endzeit (o2 end time) | End time (o2 end time) | Firmware | number | o'clock | 1 … 24 | 24 | ja | – | – | both |
| `4.3089` | `ph_manual_dostime` | Dauer Hand-Dosierung pH | Manual Dosing duration pH | Firmware | number | min | 1 … 240 | 40 | ja | – | – | both |
| `4.3090` | `ph_manual_dos_amount` | Hand-Dosiermenge pH | Manual Dosing Amount pH | Firmware | number | l | 0.1 … 10.0 | 1.0 | ja | – | – | both |
| `4.3091` | `cl_manual_dostime` | Dauer Hand-Dosierung Chlor | Manual Dosing duration mV (Chlorine) (cl manual dostime) | Firmware | number | min | 1 … 240 | 40 | ja | – | – | both |
| `4.3092` | `cl_manual_dos_amount` | Hand-Dosiermenge Chlor | Manual Dosing Amount chlorine (cl manual dos amount) | Firmware | number | l | 0.1 … 10.0 | 1.0 | ja | – | – | both |
| `4.3093` | `mv_cl_manual_dostime` | Dauer Hand-Dosierung mV (Chlor) | Manual Dosing duration mV (Chlorine) (mv cl manual dostime) | Firmware | number | min | 1 … 240 | 40 | ja | – | – | both |
| `4.3094` | `mv_cl_manual_dos_amount` | Hand-Dosiermenge mV (Chlor) | Manual Dosing Amount chlorine (mv cl manual dos amount) | Firmware | number | l | 0.1 … 10.0 | 1.0 | ja | – | – | both |
| `4.3095` | `o2_manual_dostime` | Dauer Hand-Dosierung O2 (BayroSoft) | Manual Dosing duration O2 (BayroSoft) | Firmware | number | min | 1 … 240 | 40 | ja | – | – | both |
| `4.3096` | `o2_manual_dos_amount` | Hand-Dosiermenge O2 (BayroSoft) | Manual Dosing Amount O2 (BayroSoft) | Firmware | number | l | 0.1 … 10.0 | 2.0 | ja | – | – | both |
| `4.3097` | `shock_chlorination_amount` | Dosiermenge Stoßchlorung | Dosing Amount shock chlorination | Firmware | number | l | 0.1 … 10.0 | 0.8 | ja | – | – | both |
| `4.3098` | `ph_pump_test_time` | Pumpen-Test pH | Pump Test pH | Firmware | sensor | min | 1 … 1 | 1 | ja | – | – | both |
| `4.3099` | `cl_pump_test_time` | Pumpen-Test Chlor | Pump Test Chlorine | Firmware | sensor | min | 1 … 1 | 1 | ja | – | – | both |
| `4.3100` | `mv_cl_pump_test_time` | Pumpen-Test mV (Chlor) | Pump Test mV (Chlorine) | Firmware | sensor | min | 1 … 1 | 1 | ja | – | – | both |
| `4.3101` | `o2_pump_test_time` | Pumpen-Test O2 (BayroSoft) | Pump Test O2 (BayroSoft) | Firmware | sensor | min | 1 … 1 | 1 | ja | – | – | both |
| `4.3102` | `pool_volume` | Becken-Volumen | Pool Volume | Firmware | number | m³ | 1 … 5000 | 40 | ja | – | – | both |
| `4.3103` | `ph_pump_rate` | Pumpen-Leistung pH (ph pump rate) | Pump capacity pH (ph pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3104` | `cl_pump_rate` | Pumpen-Leistung Chlor (cl pump rate) | Pump capacity Chlorine (cl pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3105` | `mv_pump_rate` | Pumpen-Leistung mV (Chlor) (mv pump rate) | Pump capacity Redox (Chlorine) (mv pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3106` | `o2_pump_rate` | Pumpen-Leistung O2 (BayroSoft) (o2 pump rate) | Pump capacity O2 (BayroSoft) (o2 pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3107` | `ph_magnet_pump_rate` | Pumpen-Leistung pH (ph magnet pump rate) | Pump capacity pH (ph magnet pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3108` | `cl_magnet_pump_rate` | Pumpen-Leistung Chlor (cl magnet pump rate) | Pump capacity Chlorine (cl magnet pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3109` | `mv_magnet_pump_rate` | Pumpen-Leistung mV (Chlor) (mv magnet pump rate) | Pump capacity Redox (Chlorine) (mv magnet pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 3.0 | ja | – | – | both |
| `4.3110` | `o2_magnet_pump_rate` | Pumpen-Leistung O2 (BayroSoft) (o2 magnet pump rate) | Pump capacity O2 (BayroSoft) (o2 magnet pump rate) | Firmware | number | l/h | 0.1 … 20.0 | 6.0 | ja | – | – | both |
| `4.3111` | `ph_pump_strokes_per_min` | Maximale Hubzahl pH | Maximum pump strokes pH | Firmware | number | /min | 1 … 240 | 60 | ja | – | – | both |
| `4.3112` | `cl_pump_strokes_per_min` | Maximale Hubzahl Chlor | Maximum pump strokes Chlorine | Firmware | number | /min | 1 … 240 | 60 | ja | – | – | both |
| `4.3113` | `mv_pump_strokes_per_min` | Maximale Hubzahl mV (Chlor) | Maximum pump strokes Redox (Chlorine) | Firmware | number | /min | 1 … 240 | 60 | ja | – | – | both |
| `4.3114` | `o2_pump_strokes_per_min` | Maximale Hubzahl O2 (BayroSoft) | Maximum pump strokes O2 (BayroSoft) | Firmware | number | /min | 1 … 240 | 60 | ja | – | – | both |
| `4.3115` | `al_cfg_power_on_delay` | Einschaltverzögerung | Start Delay (al cfg power on delay) | Firmware | number | min | 1 … 300 | 5 | ja | – | – | both |
| `4.3116` | `al_cfg_delay_flow` | Verzögerung Flow-Alarm | Delay Flow Alarm | Firmware | number | s | 0 … 300 | 5 | ja | – | – | both |
| `4.3117` | `powerdown_time` | Energiespar-Modus (powerdown time) | Powerdown Time | Firmware | number | min | 1 … 720 | 15 | ja | – | – | both |
| `4.3118` | `heating_setpoint` | Sollwert Beckentemperatur | Pool Temperature Setpoint | Firmware | number | °C | 3.0 … 50.0 | 25.0 | ja | ja | ja | both |
| `4.3119` | `heating_hysteresis` | Temperatur Hysterese | Temperature Hysteresis | Firmware | number | °C | 0.1 … 5.0 | 1.0 | ja | – | – | both |
| `4.3120` | `solar_setpoint` | Sollwert Beckentemperatur (Solar) | Pool Temperature Setpoint (Solar) | Firmware | number | °C | 3.0 … 50.0 | 25.0 | ja | ja | ja | both |
| `4.3121` | `solar_hysteresis` | Temperatur Hysterese (Solar) | Temperature Hysteresis (Solar) | Firmware | number | °C | 0.1 … 5.0 | 1.0 | ja | – | – | both |
| `4.3122` | `pc_cycle_values` | Zyklisches Senden der Messwerte | Cyclically Transmit Values | Firmware | number | days | 0 … 7 | 0 | ja | – | – | both |
| `4.3123` | `pc_cycle_alarms` | Zyklisches Senden der Alarme | Cyclically Transmit Alarms | Firmware | number | h | 0 … 24 | 0 | ja | – | – | both |
| `4.3124` | `pc_flow_time` | Uhrzeit der Durchfluss-Überprüfung | Time for Flow Test | Firmware | number | o'clock | 0 … 23 | 8 | ja | – | – | both |
| `4.3125` | `pc_last_day_values` | Messwerte des letzten Tages | Values of the last day | abgeleitet | number |  | 0 … 31 | 0 | ja | – | – | both |
| `4.3126` | `pc_last_day_of_week_values` | Messwerte des letzten Wochentags | Values of the last weekday | abgeleitet | number |  | 0 … 7 | 7 | ja | – | – | both |
| `4.3127` | `poolconnect_start_time` | Startzeit (poolconnect start time) | Start time (poolconnect start time) | Firmware | number | o'clock | 0 … 23 | 0 | ja | – | – | both |
| `4.3128` | `poolconnect_end_time` | Endzeit (poolconnect end time) | End time (poolconnect end time) | Firmware | number | o'clock | 1 … 24 | 24 | ja | – | – | both |
| `4.3129` | `comm_address` | Geräte-Adresse | Device Address | Firmware | number |  | 1 … 32 | 1 | ja | – | – | both |
| `4.3130` | `ph_probe` | Elektroden-Wechsel pH | Electrode exchange pH | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3131` | `cl_probe` | Elektroden-Wechsel Chlor | Electrode exchange Chlorine | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3132` | `mv_probe` | Elektroden-Wechsel Redox (mV) | Electrode exchange Redox (mV) | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3133` | `ph_hose` | Schlauchwechsel pH | Hose exchange pH | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3134` | `cl_hose` | Schlauchwechsel Chlor | Hose exchange Chlorine | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3135` | `mv_hose` | Schlauchwechsel Redox (Chlor) | Hose exchange Redox (Chlorine) | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3136` | `o2_hose` | Schlauchwechsel O2 (BayroSoft) | Hose exchange O2 (BayroSoft) | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3137` | `data_storage_cycle` | Speicher-Zyklus Messwertgrafik | Storage Cycle Measurement Graph | Firmware | number | min | 1 … 60 | 10 | ja | – | – | both |
| `4.3138` | `graph_min_ph` | Anzeigebereich Min. pH | Display range min. pH | Firmware | number | pH | 0.0 … 10.0 | 6.6 | ja | – | – | both |
| `4.3139` | `graph_max_ph` | Anzeigebereich Max. pH | Display range max. pH | Firmware | number | pH | 0.0 … 10.0 | 7.8 | ja | – | – | both |
| `4.3140` | `graph_min_cl` | Anzeigebereich Min. Chlor | Display range min. chlorine | Firmware | number | mg/l | 0.0 … 9.99 | 0.4 | ja | – | – | both |
| `4.3141` | `graph_max_cl` | Anzeigebereich Max. Chlor | Display range max. chlorine | Firmware | number | mg/l | 0.0 … 9.99 | 0.8 | ja | – | – | both |
| `4.3142` | `graph_min_mv` | Anzeigebereich Min. Redox (mV) | Display range min. redox (mV) | Firmware | number | mV | 0 … 999 | 500 | ja | – | – | both |
| `4.3143` | `graph_max_mv` | Anzeigebereich Max. Redox (mV) | Display range max. redox (mV) | Firmware | number | mV | 0 … 999 | 800 | ja | – | – | both |
| `4.3144` | `graph_min_t` | Anzeigebereich Min. Temperatur | Display range min. temperature | Firmware | number | °C | 0.0 … 50.0 | 10.0 | ja | – | – | both |
| `4.3145` | `graph_max_t` | Anzeigebereich Max. Temperatur | Display range max. temperature | Firmware | number | °C | 0.0 … 50.0 | 50.0 | ja | – | – | both |
| `4.3146` | `graph_min_o2` | Anzeigebereich Min. O2 (BayroSoft) | Display range min. O2 (BayroSoft) | Firmware | number | l | 0.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3147` | `graph_max_o2` | Anzeigebereich Max. O2 (BayroSoft) | Display range max. O2 (BayroSoft) | Firmware | number | l | 0.1 … 10.0 | 8.0 | ja | – | – | both |
| `4.3148` | `graph_zoom_level` | Zoomstufe der Grafik | Graph zoom level | abgeleitet | number |  | 0 … 100 | 3 | ja | – | – | both |
| `4.3149` | `contrast` | Displaykontrast | Display contrast | abgeleitet | number |  | 0 … 255 | 44 | ja | – | – | both |
| `4.3150` | `eeprom_version` | Version Datenspeicher | EEPROM version | Firmware | number |  | 0.0 … 99.99 | 1.0 | ja | – | – | both |
| `4.3151` | `serial_no` | Serien-Nr. | Serial number | Firmware | number |  | 0 … 30000 | 0 | ja | – | – | both |
| `4.3152` | `first_eventlog_page` | Erste Seite des Ereignisprotokolls | First event log page | abgeleitet | number |  | 0 … 1000 | 0 | ja | – | – | both |
| `4.3153` | `next_eventlog_page` | Nächste Seite des Ereignisprotokolls | Next event log page | abgeleitet | number |  | 0 … 1000 | 0 | ja | – | – | both |
| `4.3154` | `serial_no_is_set` | Seriennummer hinterlegt | Serial number set | abgeleitet | number |  | 0 … 1000 | 0 | ja | – | – | both |
| `4.3155` | `touch_calib_a` | Touch-Kalibrierung A | Touch calibration A | abgeleitet | number |  | -10000 … 10000 | 6695 | ja | – | – | both |
| `4.3156` | `touch_calib_b` | Touch-Kalibrierung B | Touch calibration B | abgeleitet | number |  | -10000 … 10000 | -28 | ja | – | – | both |
| `4.3157` | `touch_calib_c` | Touch-Kalibrierung C | Touch calibration C | abgeleitet | number |  | -10000 … 10000 | 4825 | ja | – | – | both |
| `4.3158` | `touch_calib_d` | Touch-Kalibrierung D | Touch calibration D | abgeleitet | number |  | -10000 … 10000 | -27 | ja | – | – | both |
| `4.3159` | `hw_cal_offset_ph` | Hardware Kal.-Offset pH | Hardware Calibration Offset pH | Firmware | number | mV | -35.0 … 35.0 | 0.0 | ja | – | – | both |
| `4.3160` | `hw_cal_factor_ph` | Hardware Kal.-Faktor pH | Hardware Calibration Factor pH | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3161` | `hw_cal_offset_mv` | Hardware Kal.-Offset mV | Hardware Calibration Offset mV | Firmware | number | mV | -50.0 … 50.0 | 0.0 | ja | – | – | both |
| `4.3162` | `hw_cal_factor_mv` | Hardware Kal.-Faktor mV | Hardware Calibration Factor mV | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3163` | `hw_cal_offset_cl1` | Hardware Kal.-Offset Cl x1 | Hardware Calibration Offset Chlorine x1 | Firmware | number | µA | -2.5 … 2.5 | 0.0 | ja | – | – | both |
| `4.3164` | `hw_cal_factor_cl1` | Hardware Kal.-Faktor Cl x1 | Hardware Calibration Factor Chlorine x1 | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3165` | `hw_cal_offset_cl10` | Hardware Kal.-Offset Cl x10 | Hardware Cal.Offset Chlorine x10 | Firmware | number | µA | -2.5 … 2.5 | 0.0 | ja | – | – | both |
| `4.3166` | `hw_cal_factor_cl10` | Hardware Kal.-Faktor Cl x10 | Hardware Cal.Factor Chlorine x10 | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3167` | `hw_cal_offset_t1` | Hardware Kal.-Offset T1 | Hardware Calibration Offset T1 | Firmware | number | Ω | -100.0 … 100.0 | 0.0 | ja | – | – | both |
| `4.3168` | `hw_cal_factor_t1` | Hardware Kal.-Faktor T1 | Hardware Calibration Factor T1 | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3169` | `hw_cal_offset_t2` | Hardware Kal.-Offset T2 | Hardware Calibration Offset T2 | Firmware | number | Ω | -100.0 … 100.0 | 0.0 | ja | – | – | both |
| `4.3170` | `hw_cal_factor_t2` | Hardware Kal.-Faktor T2 | Hardware Calibration Factor T2 | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3171` | `hw_cal_offset_t3` | Hardware Kal.-Offset T3 | Hardware Calibration Offset T3 | Firmware | number | Ω | -100.0 … 100.0 | 0.0 | ja | – | – | both |
| `4.3172` | `hw_cal_factor_t3` | Hardware Kal.-Faktor T3 | Hardware Calibration Factor T3 | Firmware | number | % | 95.0 … 105.0 | 100.0 | ja | – | – | both |
| `4.3174` | `service_ph_cal_day_month` | Service pH Kalibrierung (Tag und Monat) | Service pH calibration (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3175` | `service_ph_cal_year` | Service pH Kalibrierung (Jahr) | Service pH calibration (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3176` | `service_ph_hose_day_month` | Service pH Schlauch (Tag und Monat) | Service pH hose (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3177` | `service_ph_hose_year` | Service pH Schlauch (Jahr) | Service pH hose (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3178` | `service_ph_probe_day_month` | Service pH Sonde (Tag und Monat) | Service pH probe (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3179` | `service_ph_probe_year` | Service pH Sonde (Jahr) | Service pH probe (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3180` | `service_cl_cal_day_month` | Service Chlor Kalibrierung (Tag und Monat) | Service Chlorine calibration (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3181` | `service_cl_cal_year` | Service Chlor Kalibrierung (Jahr) | Service Chlorine calibration (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3182` | `service_cl_hose_day_month` | Service Chlor Schlauch (Tag und Monat) | Service Chlorine hose (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3183` | `service_cl_hose_year` | Service Chlor Schlauch (Jahr) | Service Chlorine hose (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3184` | `service_cl_probe_day_month` | Service Chlor Sonde (Tag und Monat) | Service Chlorine probe (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3185` | `service_cl_probe_year` | Service Chlor Sonde (Jahr) | Service Chlorine probe (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3186` | `service_mv_cal_day_month` | Service Redox Kalibrierung (Tag und Monat) | Service Redox calibration (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3187` | `service_mv_cal_year` | Service Redox Kalibrierung (Jahr) | Service Redox calibration (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3188` | `service_mv_hose_day_month` | Service Redox Schlauch (Tag und Monat) | Service Redox hose (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3189` | `service_mv_hose_year` | Service Redox Schlauch (Jahr) | Service Redox hose (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3190` | `service_mv_probe_day_month` | Service Redox Sonde (Tag und Monat) | Service Redox probe (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3191` | `service_mv_probe_year` | Service Redox Sonde (Jahr) | Service Redox probe (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3192` | `service_o2_hose_day_month` | Service Sauerstoff Schlauch (Tag und Monat) | Service Oxygen hose (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3193` | `service_o2_hose_year` | Service Sauerstoff Schlauch (Jahr) | Service Oxygen hose (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3194` | `service_t_cal_day_month` | Service Temperatur Kalibrierung (Tag und Monat) | Service Temperature calibration (day and month) | abgeleitet | number |  | 101 … 3112 | 101 | ja | – | – | both |
| `4.3195` | `service_t_cal_year` | Service Temperatur Kalibrierung (Jahr) | Service Temperature calibration (year) | abgeleitet | number |  | 2006 … 2100 | 2006 | ja | – | – | both |
| `4.3215` | `ph_dos_rate_test` | Dosierleistung (Test) (ph dos rate test) | Dosing capacity (Test) (ph dos rate test) | Firmware | number | % | 0.0 … 100.0 | 25.0 | ja | – | – | both |
| `4.3216` | `cl_dos_rate_test` | Dosierleistung (Test) (cl dos rate test) | Dosing capacity (Test) (cl dos rate test) | Firmware | number | % | 0.0 … 100.0 | 25.0 | ja | – | – | both |
| `4.3217` | `ph_pulse_length` | Impuls-Länge (Test) (ph pulse length) | Pulse length (Test) (ph pulse length) | Firmware | number | ms | 1 … 2000 | 100 | ja | – | – | both |
| `4.3218` | `cl_pulse_length` | Impuls-Länge (Test) (cl pulse length) | Pulse length (Test) (cl pulse length) | Firmware | number | ms | 1 … 2000 | 100 | ja | – | – | both |
| `4.3219` | `ph_magnet_pump_rate_test` | Max. Hubzahl pH (Test) | Maximum strokes pH (Test) | Firmware | number | /min | 1 … 240 | 60 | ja | – | – | both |
| `4.3220` | `cl_magnet_pump_rate_test` | Max. Hubzahl Cl (Test) | Maximum pump strokes Cl (Test) | Firmware | number | /min | 1 … 240 | 60 | ja | – | – | both |
| `4.3221` | `graph_email_period` | Sende Messwert-Grafik alle | Email Measurement Graphs | Firmware | number | days | 1 … 7 | 1 | ja | – | – | both |
| `4.3222` | `out1_p1_ext_timer` | Timer für externen Taster (Ausgang 1) [4.3222] | External push button timer (Output 1) [4.3222] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3223` | `out2_p1_ext_timer` | Timer für externen Taster (Ausgang 2) [4.3223] | External push button timer (Output 2) [4.3223] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3224` | `out3_p1_ext_timer` | Timer für externen Taster (Ausgang 3) [4.3224] | External push button timer (Output 3) [4.3224] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3225` | `out4_p1_ext_timer` | Timer für externen Taster (Ausgang 4) [4.3225] | External push button timer (Output 4) [4.3225] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3226` | `pump_current_off` | Strom für Pumpe aus | Current for pump off | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3227` | `pump_current_eco` | Strom für reduzierte Leistung | Current for Eco mode | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3228` | `pump_current_normal` | Strom für Normal-Betrieb | Current for normal mode | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3229` | `pump_current_high` | Strom für erhöhte Leistung | Current for increased mode | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3230` | `solar_delta_min` | Min. Differenz Solar → Pool (EIN) | Min. difference solar → pool (ON) | Firmware | number | °C | 0.5 … 10.0 | 5.0 | ja | – | – | both |
| `4.3231` | `salt_current_off` | Min.-Strom (bei 0% Dosierleistung) (salt current off) | Minimum current (at 0% dosing rate) (salt current off) | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3232` | `salt_current_max` | Max.-Strom (bei 100% Dosierleistung) (salt current max) | Maximum current (at 100% dosing rate) (salt current max) | Firmware | number | mA | 0.0 … 20.0 | 20.0 | ja | – | – | both |
| `4.3233` | `cond_lower_al` | Untere Alarmgrenze Leitfähigkeit | Lower Alarm Conductivity | Firmware | number | mS/cm | 0.0 … 10.0 | 0.0 | ja | ja | ja | both |
| `4.3234` | `cond_upper_al` | Obere Alarmgrenze Leitfähigkeit | Upper Alarm Conductivity | Firmware | number | mS/cm | 0.0 … 10.0 | 1.0 | ja | ja | ja | both |
| `4.3235` | `cond_cal_value` | Kalibrier-Wert Leitfähigkeit | Calibration value Conductivity | Firmware | number | mS/cm | 0.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3236` | `cond_slope` | Zellensteilheit | Cell slope | Firmware | number | mA/mS/cm | 1.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3237` | `can_address` | CAN-Geräte-Adresse | CAN address | Firmware | sensor |  | 1 … 1 | 1 | ja | – | – | both |
| `4.3238` | `ph_dos_correction` | Manuelle Korrektur pH | Manual adjustment pH | Firmware | number | % | -90 … 100 | 0 | ja | – | – | both |
| `4.3239` | `cl_dos_correction` | Manuelle Korrektur Chlor | Manual adjustment Chlorine | Firmware | number | % | -90 … 100 | 0 | ja | – | – | both |
| `4.3240` | `mv_dos_correction` | Manuelle Korrektur Redox (mV) | Manual adjustment Redox (mV) | Firmware | number | % | -90 … 100 | 0 | ja | – | – | both |
| `4.3241` | `ph_min_dos` | Mindest-Dosierleistung pH | Minimum dosing rate pH | Firmware | number | % | 0.0 … 99.9 | 5.0 | ja | – | – | both |
| `4.3242` | `cl_min_dos` | Mindest-Dosierleistung Chlor | Minimum dosing rate Chlorine | Firmware | number | % | 0.0 … 99.9 | 5.0 | ja | – | – | both |
| `4.3243` | `br_min_dos` | Mindest-Dosierleistung Brom | Minimum dosing rate Bromine | Firmware | number | % | 0.0 … 99.9 | 8.0 | ja | – | – | both |
| `4.3244` | `mv_min_dos_cl` | Mindest-Dosierleistung mV (Redox) (mv min dos cl) | Minimum dosing rate mV (Redox) (mv min dos cl) | Firmware | number | % | 0.0 … 99.9 | 5.0 | ja | – | – | both |
| `4.3245` | `mv_min_dos_br` | Mindest-Dosierleistung mV (Redox) (mv min dos br) | Minimum dosing rate mV (Redox) (mv min dos br) | Firmware | number | % | 0.0 … 99.9 | 8.0 | ja | – | – | both |
| `4.3246` | `clx10_r_loop` | Cl x10 Rückkopplungswiderstand | Chlorine x10 loopback resistor | Firmware | number | kΩ | 0.1 … 1000.0 | 499.0 | ja | – | – | both |
| `4.3247` | `clx10_r_in` | Cl x10 Eingangswiderstand | Chlorine x10 input resistor | Firmware | number | kΩ | 0.1 … 1000.0 | 30.1 | ja | – | – | both |
| `4.3248` | `ph_p_range_new` | p-Bereich pH (1.00pH = 10%) | Proportional range pH (1.00pH = 10%) | Firmware | number | pH | 0.0 … 20.0 | 1.5 | ja | – | – | both |
| `4.3249` | `cl_p_range_new` | p-Bereich Chlor (1.00mg/l = 10%) | P. range Chlorine (mV) (1.00mg/l = 10%) | Firmware | number | mg/l | 0.0 … 20.0 | 0.7 | ja | – | – | both |
| `4.3250` | `br_p_range_new` | p-Bereich Brom (1.00mg/l = 10%) | P. range Bromine (mV) (1.00mg/l = 10%) | Firmware | number | mg/l | 0.0 … 20.0 | 0.7 | ja | – | – | both |
| `4.3251` | `mv_p_range_cl_new` | p-Bereich Redox (mV) (100mV = 10%) (mv p range cl new) | P. range Redox (mV) (100mV = 10%) (mv p range cl new) | Firmware | number | mV | 0 … 999 | 100 | ja | – | – | both |
| `4.3252` | `mv_p_range_br_new` | p-Bereich Redox (mV) (100mV = 10%) (mv p range br new) | P. range Redox (mV) (100mV = 10%) (mv p range br new) | Firmware | number | mV | 0 … 999 | 80 | ja | – | – | both |
| `4.3253` | `flockmatic_rate` | Flockmatic Dosierleistung | Flockmatic dosing rate | Firmware | number | % | 10 … 100 | 100 | ja | – | – | both |
| `4.3254` | `out1_1_interval_on` | Einschalt-Intervall (1) (Ausgang 1) | Switch-on interval (1) (Output 1) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3255` | `out1_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 1) | Switch-off interval (1) (Output 1) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3256` | `out1_2_interval_on` | Einschalt-Intervall (2) (Ausgang 1) | Switch-on interval (2) (Output 1) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3257` | `out1_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 1) | Switch-off interval (2) (Output 1) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3258` | `out1_3_interval_on` | Einschalt-Intervall (3) (Ausgang 1) | Switch-on interval (3) (Output 1) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3259` | `out1_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 1) | Switch-off interval (3) (Output 1) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3260` | `out2_1_interval_on` | Einschalt-Intervall (1) (Ausgang 2) | Switch-on interval (1) (Output 2) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3261` | `out2_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 2) | Switch-off interval (1) (Output 2) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3262` | `out2_2_interval_on` | Einschalt-Intervall (2) (Ausgang 2) | Switch-on interval (2) (Output 2) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3263` | `out2_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 2) | Switch-off interval (2) (Output 2) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3264` | `out2_3_interval_on` | Einschalt-Intervall (3) (Ausgang 2) | Switch-on interval (3) (Output 2) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3265` | `out2_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 2) | Switch-off interval (3) (Output 2) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3266` | `out3_1_interval_on` | Einschalt-Intervall (1) (Ausgang 3) | Switch-on interval (1) (Output 3) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3267` | `out3_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 3) | Switch-off interval (1) (Output 3) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3268` | `out3_2_interval_on` | Einschalt-Intervall (2) (Ausgang 3) | Switch-on interval (2) (Output 3) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3269` | `out3_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 3) | Switch-off interval (2) (Output 3) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3270` | `out3_3_interval_on` | Einschalt-Intervall (3) (Ausgang 3) | Switch-on interval (3) (Output 3) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3271` | `out3_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 3) | Switch-off interval (3) (Output 3) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3272` | `out4_1_interval_on` | Einschalt-Intervall (1) (Ausgang 4) | Switch-on interval (1) (Output 4) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3273` | `out4_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 4) | Switch-off interval (1) (Output 4) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3274` | `out4_2_interval_on` | Einschalt-Intervall (2) (Ausgang 4) | Switch-on interval (2) (Output 4) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3275` | `out4_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 4) | Switch-off interval (2) (Output 4) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3276` | `out4_3_interval_on` | Einschalt-Intervall (3) (Ausgang 4) | Switch-on interval (3) (Output 4) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3277` | `out4_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 4) | Switch-off interval (3) (Output 4) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3278` | `clx1_r_loop` | Cl x1 Rückkopplungswiderstand | Chlorine x1 loopback resistor | Firmware | number | kΩ | 1 … 10000 | 301 | ja | – | – | both |
| `4.3279` | `clx1_r_in` | Cl x1 Eingangswiderstand | Chlorine x1 input resistor | Firmware | number | kΩ | 1 … 10000 | 100 | ja | – | – | both |
| `4.3280` | `ph_minus_amount_at_empty_signal` | Restmenge bei Niveau-Signal pH-Minus | Residual volume at level signal pH- | Firmware | number | l | 0.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3281` | `ph_plus_amount_at_empty_signal` | Restmenge bei Niveau-Signal pH-Plus | Residual volume at level signal pH+ | Firmware | number | l | 0.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3282` | `cl_amount_at_empty_signal` | Restmenge bei Niveau-Signal Chlor | Residual volume at level signal Cl | Firmware | number | l | 0.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3283` | `mv_amount_at_empty_signal` | Restmenge bei Niveau-Signal mV (Chlor) | Residual volume at level signal mV | Firmware | number | l | 0.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3284` | `o2_amount_at_empty_signal` | Restmenge bei Niveau-Signal O2 | Residual volume at level signal O2 | Firmware | number | l | 0.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3285` | `current_min_ph` | Min. Messwert pH (bei 4mA) | Minimum value pH (at 4mA) | Firmware | number | pH | 0.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3286` | `current_min_mv` | Min. Messwert Redox (mV) (bei 4mA) | Minimum value Redox (mV) (at 4mA) | Firmware | number | mV | 0 … 1000 | 0 | ja | – | – | both |
| `4.3287` | `current_min_cl` | Min. Messwert Chlor (bei 4mA) | Minimum value chlorine (at 4mA) | Firmware | number | mg/l | 0.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3288` | `current_min_br` | Min. Messwert Brom (bei 4mA) | Minimum value bromine (at 4mA) | Firmware | number | mg/l | 0.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3289` | `current_min_t1` | Min. Messwert T1 (bei 4mA) | Min. value temperature T1 (at 4mA) | Firmware | number | °C | 0.0 … 50.0 | 0.0 | ja | – | – | both |
| `4.3290` | `current_min_t2` | Min. Messwert T2 (bei 4mA) | Min. value temperature T2 (at 4mA) | Firmware | number | °C | 0.0 … 50.0 | 0.0 | ja | – | – | both |
| `4.3291` | `current_min_t3` | Min. Messwert T3 (bei 4mA) | Min. value temperature T3 (at 4mA) | Firmware | number | °C | 0.0 … 75.0 | 0.0 | ja | – | – | both |
| `4.3292` | `current_min_o2` | Min. Dosiermenge O2 (bei 4mA) | Minimum dosing amount O2 (at 4mA) | Firmware | number | l | 0.0 … 20.0 | 0.0 | ja | – | – | both |
| `4.3293` | `current_max_ph` | Max. Messwert pH (bei 20mA) | Maximum value pH (at 20mA) | Firmware | number | pH | 0.0 … 10.0 | 10.0 | ja | – | – | both |
| `4.3294` | `current_max_mv` | Max. Messwert Redox (mV) (bei 20mA) | Maximum value Redox (mV) (at 20mA) | Firmware | number | mV | 0 … 1000 | 1000 | ja | – | – | both |
| `4.3295` | `current_max_cl` | Max. Messwert Chlor (bei 20mA) | Maximum value chlorine (at 20mA) | Firmware | number | mg/l | 0.0 … 10.0 | 10.0 | ja | – | – | both |
| `4.3296` | `current_max_br` | Max. Messwert Brom (bei 20mA) | Maximum value bromine (at 20mA) | Firmware | number | mg/l | 0.0 … 10.0 | 10.0 | ja | – | – | both |
| `4.3297` | `current_max_t1` | Max. Messwert T1 (bei 20mA) | Max. value temperature T1 (at 20mA) | Firmware | number | °C | 0.0 … 50.0 | 50.0 | ja | – | – | both |
| `4.3298` | `current_max_t2` | Max. Messwert T2 (bei 20mA) | Max. value temperature T2 (at 20mA) | Firmware | number | °C | 0.0 … 50.0 | 50.0 | ja | – | – | both |
| `4.3299` | `current_max_t3` | Max. Messwert T3 (bei 20mA) | Max. value temperature T3 (at 20mA) | Firmware | number | °C | 0.0 … 75.0 | 50.0 | ja | – | – | both |
| `4.3300` | `current_max_o2` | Max. Dosiermenge O2 (bei 20mA) | Maximum dosing amount O2 (at 20mA) | Firmware | number | l | 0.0 … 20.0 | 10.0 | ja | – | – | both |
| `4.3301` | `out1_4_interval_on` | Einschalt-Intervall (4) (Ausgang 1) | Switch-on interval (4) (Output 1) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3302` | `out1_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 1) | Switch-off interval (4) (Output 1) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3303` | `out1_5_interval_on` | Einschalt-Intervall (5) (Ausgang 1) | Switch-on interval (5) (Output 1) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3304` | `out1_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 1) | Switch-off interval (5) (Output 1) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3305` | `out1_6_interval_on` | Einschalt-Intervall (6) (Ausgang 1) | Switch-on interval (6) (Output 1) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3306` | `out1_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 1) | Switch-off interval (6) (Output 1) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3307` | `out2_4_interval_on` | Einschalt-Intervall (4) (Ausgang 2) | Switch-on interval (4) (Output 2) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3308` | `out2_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 2) | Switch-off interval (4) (Output 2) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3309` | `out2_5_interval_on` | Einschalt-Intervall (5) (Ausgang 2) | Switch-on interval (5) (Output 2) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3310` | `out2_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 2) | Switch-off interval (5) (Output 2) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3311` | `out2_6_interval_on` | Einschalt-Intervall (6) (Ausgang 2) | Switch-on interval (6) (Output 2) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3312` | `out2_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 2) | Switch-off interval (6) (Output 2) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3313` | `out3_4_interval_on` | Einschalt-Intervall (4) (Ausgang 3) | Switch-on interval (4) (Output 3) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3314` | `out3_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 3) | Switch-off interval (4) (Output 3) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3315` | `out3_5_interval_on` | Einschalt-Intervall (5) (Ausgang 3) | Switch-on interval (5) (Output 3) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3316` | `out3_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 3) | Switch-off interval (5) (Output 3) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3317` | `out3_6_interval_on` | Einschalt-Intervall (6) (Ausgang 3) | Switch-on interval (6) (Output 3) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3318` | `out3_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 3) | Switch-off interval (6) (Output 3) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3319` | `out4_4_interval_on` | Einschalt-Intervall (4) (Ausgang 4) | Switch-on interval (4) (Output 4) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3320` | `out4_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 4) | Switch-off interval (4) (Output 4) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3321` | `out4_5_interval_on` | Einschalt-Intervall (5) (Ausgang 4) | Switch-on interval (5) (Output 4) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3322` | `out4_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 4) | Switch-off interval (5) (Output 4) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3323` | `out4_6_interval_on` | Einschalt-Intervall (6) (Ausgang 4) | Switch-on interval (6) (Output 4) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3324` | `out4_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 4) | Switch-off interval (6) (Output 4) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3325` | `salt_cycle` | Arbeitszyklus der Salz-Elektrolyse | Salt electrolysis working cycle | Firmware | number | s | 10 … 900 | 60 | ja | – | – | both |
| `4.3326` | `salt_pulse_length` | Pulslänge des Ansteuer-Impulses | Trigger pulse length | Firmware | number | ms | 100 … 10000 | 200 | ja | – | – | both |
| `4.3327` | `ph_block_cl_limit` | Blockiere Desinfektion wenn pH über | Block disinfection if pH is above | Firmware | number | pH | 0.1 … 2.5 | 0.25 | ja | – | – | both |
| `4.3328` | `br_dos_correction` | Manuelle Korrektur Brom | Manual adjustment Bromine | Firmware | number | % | -90 … 100 | 0 | ja | – | – | both |
| `4.3329` | `mv_br_manual_dostime` | Dauer Hand-Dosierung mV (Brom) | Manual Dosing duration mV (Bromine) | Firmware | number | min | 1 … 240 | 40 | ja | – | – | both |
| `4.3330` | `mv_br_manual_dos_amount` | Hand-Dosiermenge mV (Brom) | Manual Dosing Amount mV (Bromine) | Firmware | number | l | 0.1 … 10.0 | 1.0 | ja | – | – | both |
| `4.3331` | `mv_br_pump_test_time` | Dosier-Test mV (Brom) | Dosing Test mV (Bromine) | Firmware | sensor | min | 1 … 1 | 1 | ja | – | – | both |
| `4.3332` | `br_manual_dostime` | Dauer Hand-Dosierung Brom | Manual Dosing duration Bromine | Firmware | number | min | 1 … 240 | 40 | ja | – | – | both |
| `4.3333` | `br_manual_dos_amount` | Hand-Dosiermenge Brom | Manual Dosing Amount Bromine | Firmware | number | l | 0.1 … 10.0 | 1.0 | ja | – | – | both |
| `4.3334` | `br_pump_test_time` | Dosier-Test Brom | Dosing Test Bromine | Firmware | sensor | min | 1 … 1 | 1 | ja | – | – | both |
| `4.3335` | `heating_antifreeze` | Blockierung bei Temperaturen unter (heating antifreeze) | Blocking at temperatures below (heating antifreeze) | Firmware | number | °C | -10.0 … 30.0 | 5.0 | ja | – | – | both |
| `4.3336` | `solar_antifreeze` | Blockierung bei Temperaturen unter (solar antifreeze) | Blocking at temperatures below (solar antifreeze) | Firmware | number | °C | -10.0 … 30.0 | 5.0 | ja | – | – | both |
| `4.3337` | `br_probe` | Elektroden-Wechsel Brom | Electrode exchange Bromine | Firmware | number | months | 0 … 60 | 0 | ja | – | – | both |
| `4.3338` | `eco_tolerance_ph` | Zulässige Abweichung pH | Allowed deviation pH | Firmware | number | pH | 0.0 … 1.0 | 0.5 | ja | – | – | both |
| `4.3339` | `eco_tolerance_mv` | Zulässige Abweichung Redox (mV) | Allowed deviation Redox (mV) | Firmware | number | mV | 0 … 100 | 50 | ja | – | – | both |
| `4.3340` | `eco_tolerance_cl` | Zulässige Abweichung Chlor | Allowed deviation chlorine | Firmware | number | mg/l | 0.0 … 1.0 | 0.5 | ja | – | – | both |
| `4.3341` | `eco_tolerance_br` | Zulässige Abweichung Brom | Allowed deviation bromine | Firmware | number | mg/l | 0.0 … 1.0 | 0.5 | ja | – | – | both |
| `4.3342` | `eco_tolerance_t` | Zulässige Abweichung Temperatur | Allowed deviation temperature | Firmware | number | °C | 0.0 … 10.0 | 2.5 | ja | – | – | both |
| `4.3343` | `out1_timer` | Timer-Funktion Einschaltdauer (Ausgang 1) | Timer function switch-on time (Output 1) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3344` | `out2_timer` | Timer-Funktion Einschaltdauer (Ausgang 2) | Timer function switch-on time (Output 2) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3345` | `out3_timer` | Timer-Funktion Einschaltdauer (Ausgang 3) | Timer function switch-on time (Output 3) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3346` | `out4_timer` | Timer-Funktion Einschaltdauer (Ausgang 4) | Timer function switch-on time (Output 4) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3347` | `current_off_dos_ph` | Min.-Strom (bei 0% Dosierleistung) (current off dos ph) | Minimum current (at 0% dosing rate) (current off dos ph) | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3348` | `current_max_dos_ph_old` | Max.-Strom (bei 100% Dosierleistung) (current max dos ph old) | Maximum current (at 100% dosing rate) (current max dos ph old) | Firmware | number | mA | 0.0 … 20.0 | 20.0 | ja | – | – | both |
| `4.3349` | `current_off_dos_disinf` | Min.-Strom (bei 0% Dosierleistung) (current off dos disinf) | Minimum current (at 0% dosing rate) (current off dos disinf) | Firmware | number | mA | 0.0 … 20.0 | 4.0 | ja | – | – | both |
| `4.3350` | `current_max_dos_disinf` | Max.-Strom (bei 100% Dosierleistung) (current max dos disinf) | Maximum current (at 100% dosing rate) (current max dos disinf) | Firmware | number | mA | 0.0 … 20.0 | 20.0 | ja | – | – | both |
| `4.3351` | `graph_min_br` | Anzeigebereich Min. Brom | Display range min. bromine | Firmware | number | mg/l | 0.0 … 9.99 | 0.4 | ja | – | – | both |
| `4.3352` | `graph_max_br` | Anzeigebereich Max. Brom | Display range max. bromine | Firmware | number | mg/l | 0.0 … 9.99 | 0.8 | ja | – | – | both |
| `4.3353` | `ph_minus_amount_level_alarm` | Niveau-Alarm pH-Minus (Restmenge) | Level alarm pH-Minus (residual volume) | Firmware | number | l | 0.0 … 10.0 | 0.5 | ja | – | – | both |
| `4.3354` | `ph_plus_amount_level_alarm` | Niveau-Alarm pH-Plus (Restmenge) | Level alarm pH-Plus (residual volume) | Firmware | number | l | 0.0 … 10.0 | 0.5 | ja | – | – | both |
| `4.3355` | `cl_amount_level_alarm` | Niveau-Alarm Chlor (Restmenge) | Level alarm Cl (residual volume) | Firmware | number | l | 0.0 … 10.0 | 0.5 | ja | – | – | both |
| `4.3356` | `mv_amount_level_alarm` | Niveau-Alarm mV (Restmenge) | Level alarm mV (residual volume) | Firmware | number | l | 0.0 … 10.0 | 0.5 | ja | – | – | both |
| `4.3357` | `o2_amount_level_alarm` | Niveau-Alarm O2 (Restmenge) | Level alarm O2 (residual volume) | Firmware | number | l | 0.0 … 10.0 | 0.5 | ja | – | – | both |
| `4.3358` | `rtc_offset_linux_to_pm5_low` | Time offset Linux -> PM5 (low) | Time offset Linux -> PM5 (low) | Firmware | number |  | -32768 … 32767 | 0 | ja | – | – | both |
| `4.3359` | `rtc_offset_linux_to_pm5_high` | Time offset Linux -> PM5 (high) | Time offset Linux -> PM5 (high) | Firmware | number |  | -32768 … 32767 | 0 | ja | – | – | both |
| `4.3360` | `rtc_offset_linux_to_rrd_low` | Time offset Linux -> RRD (low) | Time offset Linux -> RRD (low) | Firmware | number |  | -32768 … 32767 | 0 | ja | – | – | both |
| `4.3361` | `rtc_offset_linux_to_rrd_high` | Time offset Linux -> RRD (high) | Time offset Linux -> RRD (high) | Firmware | number |  | -32768 … 32767 | 0 | ja | – | – | both |
| `4.3362` | `out1_p1_switch_delay` | Schaltverzögerung (Ausgang 1) [4.3362] | Switch delay (Output 1) [4.3362] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3363` | `out1_max_on_time` | Maximale Einschaltzeit (Ausgang 1) [4.3363] | Max. ON time (Output 1) [4.3363] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3364` | `out2_p1_switch_delay` | Schaltverzögerung (Ausgang 2) [4.3364] | Switch delay (Output 2) [4.3364] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3365` | `out2_max_on_time` | Maximale Einschaltzeit (Ausgang 2) [4.3365] | Max. ON time (Output 2) [4.3365] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3366` | `out3_p1_switch_delay` | Schaltverzögerung (Ausgang 3) [4.3366] | Switch delay (Output 3) [4.3366] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3367` | `out3_max_on_time` | Maximale Einschaltzeit (Ausgang 3) | Max. ON time (Output 3) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3368` | `out4_p1_switch_delay` | Schaltverzögerung (Ausgang 4) [4.3368] | Switch delay (Output 4) [4.3368] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3369` | `out4_max_on_time` | Maximale Einschaltzeit (Ausgang 4) | Max. ON time (Output 4) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3370` | `previous_software_version` | Vorherige Software Version | Previous software version | Firmware | number |  | 0 … 32767 | 0 | ja | – | – | both |
| `4.3371` | `current_software_version` | Aktuelle Software Version | Current software version | Firmware | number |  | 0 … 32767 | 920 | ja | – | – | both |
| `4.3372` | `clt_cal_value` | Kalibrier-Wert Gesamtchlor (DPD4) | Cal. Value Total Chlorine (DPD 4) | Firmware | number | mg/l | 0.25 … 10.0 | 0.65 | ja | – | – | both |
| `4.3373` | `clt_slope` | Sensorsteilheit Gesamtchlor | Total Chlorine Sensor slope | Firmware | number | mA/mg/l | 0.5 … 50.0 | 3.2 | ja | – | – | both |
| `4.3374` | `clt_offset` | Nullpunkt-Verschiebung Gesamtchlor | Offset Total Chlorine | Firmware | number | mg/l | -1.0 … 1.0 | 0.0 | ja | – | – | both |
| `4.3375` | `email_smtp_port` | SMTP Port (25, 465, 587, …) | SMTP Port (25, 465, 587, …) | Firmware | number |  | 0 … 9999 | 25 | ja | – | – | both |
| `4.3376` | `whirlpool_setpoint` | Sollwert Whirlpool-Temperatur | Whirlpool Temperature Setpoint | Firmware | number | °C | 3.0 … 50.0 | 25.0 | ja | ja | ja | both |
| `4.3377` | `ph_dostime_delta` | Annäherung mindestens (ph dostime delta) | Approximation at least (ph dostime delta) | Firmware | number | pH | 0.0 … 0.5 | 0.05 | ja | – | – | both |
| `4.3378` | `mv_dostime_delta_cl` | Annäherung mindestens (mv dostime delta cl) | Approximation at least (mv dostime delta cl) | Firmware | number | mV | 0 … 50 | 3 | ja | – | – | both |
| `4.3379` | `mv_dostime_delta_br` | Annäherung mindestens (mv dostime delta br) | Approximation at least (mv dostime delta br) | Firmware | number | mV | 0 … 50 | 3 | ja | – | – | both |
| `4.3380` | `cl_dostime_delta` | Annäherung mindestens (cl dostime delta) | Approximation at least (cl dostime delta) | Firmware | number | mg/l | 0.0 … 0.5 | 0.05 | ja | – | – | both |
| `4.3381` | `br_dostime_delta` | Annäherung mindestens (br dostime delta) | Approximation at least (br dostime delta) | Firmware | number | mg/l | 0.0 … 0.5 | 0.05 | ja | – | – | both |
| `4.3382` | `ph_max_intelligent_dostime` | Intervall Dosierüberwachung pH (ph max intelligent dostime) | Interval dosing monitoring pH (ph max intelligent dostime) | Firmware | number | min | 0 … 999 | 60 | ja | – | – | both |
| `4.3383` | `mv_max_intelligent_dostime_cl` | Intervall Dosierüberwachung mV (mv max intelligent dostime cl) | Interval dosing monitoring mV (mv max intelligent dostime cl) | Firmware | number | min | 0 … 999 | 90 | ja | – | – | both |
| `4.3384` | `mv_max_intelligent_dostime_br` | Intervall Dosierüberwachung mV (mv max intelligent dostime br) | Interval dosing monitoring mV (mv max intelligent dostime br) | Firmware | number | min | 0 … 999 | 90 | ja | – | – | both |
| `4.3385` | `cl_max_intelligent_dostime` | Intervall Dosierüberwachung Chlor (cl max intelligent dostime) | Interval dosing monitoring Chlorine (cl max intelligent dostime) | Firmware | number | min | 0 … 999 | 60 | ja | – | – | both |
| `4.3386` | `br_max_intelligent_dostime` | Intervall Dosierüberwachung Brom (br max intelligent dostime) | Interval dosing monitoring Bromine (br max intelligent dostime) | Firmware | number | min | 0 … 999 | 60 | ja | – | – | both |
| `4.3387` | `out5_p1_ext_timer` | Timer für externen Taster (Ausgang 5) [4.3387] | External push button timer (Output 5) [4.3387] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3388` | `out5_timer` | Timer-Funktion Einschaltdauer (Ausgang 5) | Timer function switch-on time (Output 5) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3389` | `out5_1_interval_on` | Einschalt-Intervall (1) (Ausgang 5) | Switch-on interval (1) (Output 5) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3390` | `out5_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 5) | Switch-off interval (1) (Output 5) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3391` | `out5_2_interval_on` | Einschalt-Intervall (2) (Ausgang 5) | Switch-on interval (2) (Output 5) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3392` | `out5_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 5) | Switch-off interval (2) (Output 5) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3393` | `out5_3_interval_on` | Einschalt-Intervall (3) (Ausgang 5) | Switch-on interval (3) (Output 5) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3394` | `out5_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 5) | Switch-off interval (3) (Output 5) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3395` | `out5_4_interval_on` | Einschalt-Intervall (4) (Ausgang 5) | Switch-on interval (4) (Output 5) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3396` | `out5_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 5) | Switch-off interval (4) (Output 5) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3397` | `out5_5_interval_on` | Einschalt-Intervall (5) (Ausgang 5) | Switch-on interval (5) (Output 5) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3398` | `out5_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 5) | Switch-off interval (5) (Output 5) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3399` | `out5_6_interval_on` | Einschalt-Intervall (6) (Ausgang 5) | Switch-on interval (6) (Output 5) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3400` | `out5_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 5) | Switch-off interval (6) (Output 5) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3401` | `out5_p1_switch_delay` | Schaltverzögerung (Ausgang 5) [4.3401] | Switch delay (Output 5) [4.3401] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3402` | `out5_max_on_time` | Maximale Einschaltzeit (Ausgang 5) | Max. ON time (Output 5) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3403` | `out6_p1_ext_timer` | Timer für externen Taster (Ausgang 6) [4.3403] | External push button timer (Output 6) [4.3403] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3404` | `out6_timer` | Timer-Funktion Einschaltdauer (Ausgang 6) | Timer function switch-on time (Output 6) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3405` | `out6_1_interval_on` | Einschalt-Intervall (1) (Ausgang 6) | Switch-on interval (1) (Output 6) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3406` | `out6_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 6) | Switch-off interval (1) (Output 6) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3407` | `out6_2_interval_on` | Einschalt-Intervall (2) (Ausgang 6) | Switch-on interval (2) (Output 6) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3408` | `out6_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 6) | Switch-off interval (2) (Output 6) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3409` | `out6_3_interval_on` | Einschalt-Intervall (3) (Ausgang 6) | Switch-on interval (3) (Output 6) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3410` | `out6_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 6) | Switch-off interval (3) (Output 6) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3411` | `out6_4_interval_on` | Einschalt-Intervall (4) (Ausgang 6) | Switch-on interval (4) (Output 6) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3412` | `out6_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 6) | Switch-off interval (4) (Output 6) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3413` | `out6_5_interval_on` | Einschalt-Intervall (5) (Ausgang 6) | Switch-on interval (5) (Output 6) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3414` | `out6_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 6) | Switch-off interval (5) (Output 6) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3415` | `out6_6_interval_on` | Einschalt-Intervall (6) (Ausgang 6) | Switch-on interval (6) (Output 6) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3416` | `out6_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 6) | Switch-off interval (6) (Output 6) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3417` | `out6_p1_switch_delay` | Schaltverzögerung (Ausgang 6) [4.3417] | Switch delay (Output 6) [4.3417] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3418` | `out6_max_on_time` | Maximale Einschaltzeit (Ausgang 6) | Max. ON time (Output 6) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3419` | `out7_p1_ext_timer` | Timer für externen Taster (Ausgang 7) [4.3419] | External push button timer (Output 7) [4.3419] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3420` | `out7_timer` | Timer-Funktion Einschaltdauer (Ausgang 7) | Timer function switch-on time (Output 7) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3421` | `out7_1_interval_on` | Einschalt-Intervall (1) (Ausgang 7) | Switch-on interval (1) (Output 7) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3422` | `out7_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 7) | Switch-off interval (1) (Output 7) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3423` | `out7_2_interval_on` | Einschalt-Intervall (2) (Ausgang 7) | Switch-on interval (2) (Output 7) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3424` | `out7_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 7) | Switch-off interval (2) (Output 7) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3425` | `out7_3_interval_on` | Einschalt-Intervall (3) (Ausgang 7) | Switch-on interval (3) (Output 7) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3426` | `out7_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 7) | Switch-off interval (3) (Output 7) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3427` | `out7_4_interval_on` | Einschalt-Intervall (4) (Ausgang 7) | Switch-on interval (4) (Output 7) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3428` | `out7_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 7) | Switch-off interval (4) (Output 7) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3429` | `out7_5_interval_on` | Einschalt-Intervall (5) (Ausgang 7) | Switch-on interval (5) (Output 7) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3430` | `out7_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 7) | Switch-off interval (5) (Output 7) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3431` | `out7_6_interval_on` | Einschalt-Intervall (6) (Ausgang 7) | Switch-on interval (6) (Output 7) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3432` | `out7_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 7) | Switch-off interval (6) (Output 7) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3433` | `out7_p1_switch_delay` | Schaltverzögerung (Ausgang 7) [4.3433] | Switch delay (Output 7) [4.3433] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3434` | `out7_max_on_time` | Maximale Einschaltzeit (Ausgang 7) | Max. ON time (Output 7) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3435` | `out8_p1_ext_timer` | Timer für externen Taster (Ausgang 8) [4.3435] | External push button timer (Output 8) [4.3435] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3436` | `out8_timer` | Timer-Funktion Einschaltdauer (Ausgang 8) | Timer function switch-on time (Output 8) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3437` | `out8_1_interval_on` | Einschalt-Intervall (1) (Ausgang 8) | Switch-on interval (1) (Output 8) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3438` | `out8_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 8) | Switch-off interval (1) (Output 8) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3439` | `out8_2_interval_on` | Einschalt-Intervall (2) (Ausgang 8) | Switch-on interval (2) (Output 8) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3440` | `out8_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 8) | Switch-off interval (2) (Output 8) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3441` | `out8_3_interval_on` | Einschalt-Intervall (3) (Ausgang 8) | Switch-on interval (3) (Output 8) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3442` | `out8_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 8) | Switch-off interval (3) (Output 8) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3443` | `out8_4_interval_on` | Einschalt-Intervall (4) (Ausgang 8) | Switch-on interval (4) (Output 8) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3444` | `out8_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 8) | Switch-off interval (4) (Output 8) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3445` | `out8_5_interval_on` | Einschalt-Intervall (5) (Ausgang 8) | Switch-on interval (5) (Output 8) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3446` | `out8_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 8) | Switch-off interval (5) (Output 8) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3447` | `out8_6_interval_on` | Einschalt-Intervall (6) (Ausgang 8) | Switch-on interval (6) (Output 8) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3448` | `out8_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 8) | Switch-off interval (6) (Output 8) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3449` | `out8_p1_switch_delay` | Schaltverzögerung (Ausgang 8) [4.3449] | Switch delay (Output 8) [4.3449] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3450` | `out8_max_on_time` | Maximale Einschaltzeit (Ausgang 8) | Max. ON time (Output 8) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3451` | `out9_p1_ext_timer` | Timer für externen Taster (Ausgang 9) [4.3451] | External push button timer (Output 9) [4.3451] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3452` | `out9_timer` | Timer-Funktion Einschaltdauer (Ausgang 9) | Timer function switch-on time (Output 9) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3453` | `out9_1_interval_on` | Einschalt-Intervall (1) (Ausgang 9) | Switch-on interval (1) (Output 9) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3454` | `out9_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 9) | Switch-off interval (1) (Output 9) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3455` | `out9_2_interval_on` | Einschalt-Intervall (2) (Ausgang 9) | Switch-on interval (2) (Output 9) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3456` | `out9_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 9) | Switch-off interval (2) (Output 9) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3457` | `out9_3_interval_on` | Einschalt-Intervall (3) (Ausgang 9) | Switch-on interval (3) (Output 9) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3458` | `out9_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 9) | Switch-off interval (3) (Output 9) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3459` | `out9_4_interval_on` | Einschalt-Intervall (4) (Ausgang 9) | Switch-on interval (4) (Output 9) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3460` | `out9_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 9) | Switch-off interval (4) (Output 9) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3461` | `out9_5_interval_on` | Einschalt-Intervall (5) (Ausgang 9) | Switch-on interval (5) (Output 9) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3462` | `out9_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 9) | Switch-off interval (5) (Output 9) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3463` | `out9_6_interval_on` | Einschalt-Intervall (6) (Ausgang 9) | Switch-on interval (6) (Output 9) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3464` | `out9_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 9) | Switch-off interval (6) (Output 9) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3465` | `out9_p1_switch_delay` | Schaltverzögerung (Ausgang 9) [4.3465] | Switch delay (Output 9) [4.3465] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3466` | `out9_max_on_time` | Maximale Einschaltzeit (Ausgang 9) | Max. ON time (Output 9) | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3467` | `out10_p1_ext_timer` | Timer für externen Taster (Ausgang 10) [4.3467] | External push button timer (Output 10) [4.3467] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3468` | `out10_timer` | Timer-Funktion Einschaltdauer (Ausgang 10) | Timer function switch-on time (Output 10) | Firmware | number | min | 0.1 … 720.0 | 5.0 | ja | – | – | both |
| `4.3469` | `out10_1_interval_on` | Einschalt-Intervall (1) (Ausgang 10) | Switch-on interval (1) (Output 10) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3470` | `out10_1_interval_off` | Ausschalt-Intervall (1) (Ausgang 10) | Switch-off interval (1) (Output 10) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3471` | `out10_2_interval_on` | Einschalt-Intervall (2) (Ausgang 10) | Switch-on interval (2) (Output 10) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3472` | `out10_2_interval_off` | Ausschalt-Intervall (2) (Ausgang 10) | Switch-off interval (2) (Output 10) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3473` | `out10_3_interval_on` | Einschalt-Intervall (3) (Ausgang 10) | Switch-on interval (3) (Output 10) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3474` | `out10_3_interval_off` | Ausschalt-Intervall (3) (Ausgang 10) | Switch-off interval (3) (Output 10) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3475` | `out10_4_interval_on` | Einschalt-Intervall (4) (Ausgang 10) | Switch-on interval (4) (Output 10) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3476` | `out10_4_interval_off` | Ausschalt-Intervall (4) (Ausgang 10) | Switch-off interval (4) (Output 10) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3477` | `out10_5_interval_on` | Einschalt-Intervall (5) (Ausgang 10) | Switch-on interval (5) (Output 10) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3478` | `out10_5_interval_off` | Ausschalt-Intervall (5) (Ausgang 10) | Switch-off interval (5) (Output 10) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3479` | `out10_6_interval_on` | Einschalt-Intervall (6) (Ausgang 10) | Switch-on interval (6) (Output 10) | Firmware | number | min | 1 … 720 | 10 | ja | – | – | both |
| `4.3480` | `out10_6_interval_off` | Ausschalt-Intervall (6) (Ausgang 10) | Switch-off interval (6) (Output 10) | Firmware | number | min | 1 … 720 | 20 | ja | – | – | both |
| `4.3481` | `out10_p1_switch_delay` | Schaltverzögerung (Ausgang 10) [4.3481] | Switch delay (Output 10) [4.3481] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3482` | `out10_max_on_time` | Maximale Einschaltzeit (Ausgang 10) [4.3482] | Max. ON time (Output 10) [4.3482] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3483` | `backwash_time` | Dauer Rückpülung | Backwash duration | Firmware | number | min | 0.0 … 60.0 | 5.0 | ja | – | – | both |
| `4.3484` | `rinse_time` | Dauer Klarspülen | Rinse duration | Firmware | number | min | 0.0 … 60.0 | 2.5 | ja | – | – | both |
| `4.3485` | `empty_filter_time` | Absenkung im Filter vor Rückspülung | Lowering in filter before backwash | Firmware | number | min | 0.0 … 60.0 | 0.0 | ja | – | – | both |
| `4.3486` | `pump_pause_before_switching` | Filterpumpenstopp vor dem Schalten | Filter pump stop before switching | Firmware | number | s | 0 … 240 | 5 | ja | – | – | both |
| `4.3487` | `heating_activate_pump_temp` | Pumpe einschalten, falls Temperatur kleiner (heating activate pump temp) | Activate pump, if temp. below (heating activate pump temp) | Firmware | number | °C | 0.1 … 50.0 | 30.0 | ja | – | – | both |
| `4.3488` | `solar_activate_pump_temp` | Pumpe einschalten, falls Temperatur kleiner (solar activate pump temp) | Activate pump, if temp. below (solar activate pump temp) | Firmware | number | °C | 0.1 … 50.0 | 30.0 | ja | – | – | both |
| `4.3489` | `solar_activate_pump_delta` | Pumpe einschalten, falls Temp.-Diff. größer | Activate pump, if delta temp. above | Firmware | number | °C | 0.1 … 10.0 | 5.0 | ja | – | – | both |
| `4.3490` | `out6_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 6) | Lag time to extend blocking of dosing (Output 6) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3491` | `out6_high_temp` | Obere Temperaturgrenze | Upper temperature limit | Firmware | number | °C | 10.0 … 50.0 | 30.0 | ja | – | – | both |
| `4.3492` | `out6_low_temp` | Untere Temperaturgrenze | Lower temperature limit | Firmware | number | °C | 0.0 … 40.0 | 5.0 | ja | – | – | both |
| `4.3493` | `pump_switch1_delay` | Schaltverzögerung (1) | Switching delay (1) | Firmware | number | s | 0 … 7200 | 0 | ja | – | – | both |
| `4.3494` | `pump_switch2_delay` | Schaltverzögerung (2) | Switching delay (2) | Firmware | number | s | 0 … 7200 | 0 | ja | – | – | both |
| `4.3495` | `pump_switch3_delay` | Schaltverzögerung (3) | Switching delay (3) | Firmware | number | s | 0 … 7200 | 0 | ja | – | – | both |
| `4.3496` | `current_min_dos_ph` | Min.-Strom (bei 0% Dosierleistung) (current min dos ph) | Minimum current (at 0% dosing rate) (current min dos ph) | Firmware | number | mA | 0.0 … 40.0 | 4.0 | ja | – | – | both |
| `4.3497` | `current_max_dos_ph` | Max.-Strom (bei 100% Dosierleistung) (current max dos ph) | Maximum current (at 100% dosing rate) (current max dos ph) | Firmware | number | mA | 0.0 … 40.0 | 20.0 | ja | – | – | both |
| `4.3498` | `current_min_dos_mv` | Min.-Strom (bei 0% Dosierleistung) (current min dos mv) | Minimum current (at 0% dosing rate) (current min dos mv) | Firmware | number | mA | 0.0 … 40.0 | 4.0 | ja | – | – | both |
| `4.3499` | `current_max_dos_mv` | Max.-Strom (bei 100% Dosierleistung) (current max dos mv) | Maximum current (at 100% dosing rate) (current max dos mv) | Firmware | number | mA | 0.0 … 40.0 | 20.0 | ja | – | – | both |
| `4.3500` | `current_min_dos_cl` | Min.-Strom (bei 0% Dosierleistung) (current min dos cl) | Minimum current (at 0% dosing rate) (current min dos cl) | Firmware | number | mA | 0.0 … 40.0 | 4.0 | ja | – | – | both |
| `4.3501` | `current_max_dos_cl` | Max.-Strom (bei 100% Dosierleistung) (current max dos cl) | Maximum current (at 100% dosing rate) (current max dos cl) | Firmware | number | mA | 0.0 … 40.0 | 20.0 | ja | – | – | both |
| `4.3502` | `current_min_dos_ph_plus` | Min.-Strom (bei 0% Dosierleistung) (current min dos ph plus) | Minimum current (at 0% dosing rate) (current min dos ph plus) | Firmware | number | mA | 0.0 … 40.0 | 4.0 | ja | – | – | both |
| `4.3503` | `current_max_dos_ph_plus` | Max.-Strom (bei 100% Dosierleistung) (current max dos ph plus) | Maximum current (at 100% dosing rate) (current max dos ph plus) | Firmware | number | mA | 0.0 … 40.0 | 20.0 | ja | – | – | both |
| `4.3504` | `pump_switch4_delay` | Schaltverzögerung (4) | Switching delay (4) | Firmware | number | s | 0 … 7200 | 0 | ja | – | – | both |
| `4.3505` | `pump_switch5_delay` | Schaltverzögerung (5) | Switching delay (5) | Firmware | number | s | 0 … 7200 | 0 | ja | – | – | both |
| `4.3506` | `pump_switch6_delay` | Schaltverzögerung (6) | Switching delay (6) | Firmware | number | s | 0 … 7200 | 0 | ja | – | – | both |
| `4.3507` | `salt_lower_al` | Untere Alarmgrenze Salz-Gehalt | Lower Alarm level of salt | Firmware | number | g/l | 0.0 … 15.0 | 1.0 | ja | ja | ja | both |
| `4.3508` | `salt_upper_al` | Obere Alarmgrenze Salz-Gehalt | Upper Alarm level of salt | Firmware | sensor | g/l | 15.0 … 15.0 | 15.0 | ja | ja | ja | both |
| `4.3509` | `salt_warning` | Untere Warngrenze Salz-Gehalt | Lower Warning level of salt | Firmware | number | g/l | 0.0 … 15.0 | 2.0 | ja | ja | ja | both |
| `4.3510` | `salt_setpoint` | Gewünschter Salz-Gehalt | Desired level of salt | Firmware | number | g/l | 0.0 … 12.0 | 3.0 | ja | – | – | both |
| `4.3511` | `salt_display_factor` | Faktor für Anzeige Salz-Gehalt | Factor for level of salt display | Firmware | number | % | 50.0 … 200.0 | 100.0 | ja | – | – | both |
| `4.3512` | `flock_pump_rate` | Dosierleistung Flockmatic-Pumpe | Flockmatic pump dosing rate | Firmware | number | ml/h | 1 … 1500 | 20 | ja | – | – | both |
| `4.3513` | `flock_desired_rate` | Gewünschte Quickflock-Dosierleistung | Desired Quickflock dosing rate | Firmware | number | ml/h | 1 … 1500 | 20 | ja | – | – | both |
| `4.3514` | `flock_min_on_time` | Min. Einschaltdauer Flockmatic-Pumpe | Minimum ON time Flockmatic pump | Firmware | number | s | 5 … 600 | 10 | ja | – | – | both |
| `4.3515` | `solar_delta_min_off` | Min. Differenz Solar → Pool (AUS) | Min. difference solar → pool (OFF) | Firmware | number | °C | 0.0 … 5.0 | 1.0 | ja | – | – | both |
| `4.3516` | `current_min_clt` | Min. Gesamtchlor-Wert (bei 4mA) | Min. value total chlorine (at 4mA) | Firmware | number | mg/l | 0.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3517` | `current_max_clt` | Max. Gesamtchlor-Wert (bei 20mA) | Max. value total chlorine (at 20mA) | Firmware | number | mg/l | 0.0 … 10.0 | 5.0 | ja | – | – | both |
| `4.3518` | `current_min_clc` | Min. Wert gebundenes Chlor (bei 4mA) | Min. value combined chlorine (at 4mA) | Firmware | number | mg/l | 0.0 … 10.0 | 0.05 | ja | – | – | both |
| `4.3519` | `current_max_clc` | Max. Wert gebundenes Chlor (bei 20mA) | Max. value combined chlorine (at 20mA) | Firmware | number | mg/l | 0.0 … 10.0 | 2.0 | ja | – | – | both |
| `4.3522` | `out1_p1_max_on_time` | Maximale Einschaltzeit (Ausgang 1) [4.3522] | Max. ON time (Output 1) [4.3522] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3523` | `out1_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 1) [4.3523] | Switch ON, if level above (Output 1) [4.3523] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3524` | `out1_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 1) [4.3524] | Switch OFF, if level below (Output 1) [4.3524] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3525` | `out1_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 1) [4.3525] | Switch ON, if level below (Output 1) [4.3525] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3526` | `out1_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 1) [4.3526] | Switch OFF, if level above (Output 1) [4.3526] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3527` | `out1_p2_ext_timer` | Timer für externen Taster (Ausgang 1) [4.3527] | External push button timer (Output 1) [4.3527] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3528` | `out1_p2_switch_delay` | Schaltverzögerung (Ausgang 1) [4.3528] | Switch delay (Output 1) [4.3528] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3529` | `out1_p2_max_on_time` | Maximale Einschaltzeit (Ausgang 1) [4.3529] | Max. ON time (Output 1) [4.3529] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3530` | `out1_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 1) [4.3530] | Switch ON, if level above (Output 1) [4.3530] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3531` | `out1_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 1) [4.3531] | Switch OFF, if level below (Output 1) [4.3531] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3532` | `out1_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 1) [4.3532] | Switch ON, if level below (Output 1) [4.3532] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3533` | `out1_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 1) [4.3533] | Switch OFF, if level above (Output 1) [4.3533] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3534` | `out1_p3_ext_timer` | Timer für externen Taster (Ausgang 1) [4.3534] | External push button timer (Output 1) [4.3534] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3535` | `out1_p3_switch_delay` | Schaltverzögerung (Ausgang 1) [4.3535] | Switch delay (Output 1) [4.3535] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3536` | `out1_p3_max_on_time` | Maximale Einschaltzeit (Ausgang 1) [4.3536] | Max. ON time (Output 1) [4.3536] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3537` | `out1_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 1) [4.3537] | Switch ON, if level above (Output 1) [4.3537] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3538` | `out1_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 1) [4.3538] | Switch OFF, if level below (Output 1) [4.3538] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3539` | `out1_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 1) [4.3539] | Switch ON, if level below (Output 1) [4.3539] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3540` | `out1_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 1) [4.3540] | Switch OFF, if level above (Output 1) [4.3540] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3541` | `out2_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 2) [4.3541] | Switch ON, if level above (Output 2) [4.3541] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3542` | `out2_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 2) [4.3542] | Switch OFF, if level below (Output 2) [4.3542] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3543` | `out2_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 2) [4.3543] | Switch ON, if level below (Output 2) [4.3543] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3544` | `out2_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 2) [4.3544] | Switch OFF, if level above (Output 2) [4.3544] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3545` | `out3_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 3) [4.3545] | Switch ON, if level above (Output 3) [4.3545] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3546` | `out3_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 3) [4.3546] | Switch OFF, if level below (Output 3) [4.3546] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3547` | `out3_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 3) [4.3547] | Switch ON, if level below (Output 3) [4.3547] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3548` | `out3_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 3) [4.3548] | Switch OFF, if level above (Output 3) [4.3548] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3549` | `out4_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 4) [4.3549] | Switch ON, if level above (Output 4) [4.3549] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3550` | `out4_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 4) [4.3550] | Switch OFF, if level below (Output 4) [4.3550] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3551` | `out4_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 4) [4.3551] | Switch ON, if level below (Output 4) [4.3551] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3552` | `out4_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 4) [4.3552] | Switch OFF, if level above (Output 4) [4.3552] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3553` | `out5_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 5) [4.3553] | Switch ON, if level above (Output 5) [4.3553] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3554` | `out5_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 5) [4.3554] | Switch OFF, if level below (Output 5) [4.3554] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3555` | `out5_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 5) [4.3555] | Switch ON, if level below (Output 5) [4.3555] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3556` | `out5_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 5) [4.3556] | Switch OFF, if level above (Output 5) [4.3556] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3557` | `out6_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 6) [4.3557] | Switch ON, if level above (Output 6) [4.3557] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3558` | `out6_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 6) [4.3558] | Switch OFF, if level below (Output 6) [4.3558] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3559` | `out6_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 6) [4.3559] | Switch ON, if level below (Output 6) [4.3559] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3560` | `out6_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 6) [4.3560] | Switch OFF, if level above (Output 6) [4.3560] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3561` | `out7_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 7) [4.3561] | Switch ON, if level above (Output 7) [4.3561] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3562` | `out7_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 7) [4.3562] | Switch OFF, if level below (Output 7) [4.3562] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3563` | `out7_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 7) [4.3563] | Switch ON, if level below (Output 7) [4.3563] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3564` | `out7_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 7) [4.3564] | Switch OFF, if level above (Output 7) [4.3564] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3565` | `out8_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 8) [4.3565] | Switch ON, if level above (Output 8) [4.3565] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3566` | `out8_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 8) [4.3566] | Switch OFF, if level below (Output 8) [4.3566] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3567` | `out8_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 8) [4.3567] | Switch ON, if level below (Output 8) [4.3567] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3568` | `out8_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 8) [4.3568] | Switch OFF, if level above (Output 8) [4.3568] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3569` | `out9_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 9) [4.3569] | Switch ON, if level above (Output 9) [4.3569] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3570` | `out9_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 9) [4.3570] | Switch OFF, if level below (Output 9) [4.3570] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3571` | `out9_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 9) [4.3571] | Switch ON, if level below (Output 9) [4.3571] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3572` | `out9_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 9) [4.3572] | Switch OFF, if level above (Output 9) [4.3572] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3573` | `out10_p1_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 10) [4.3573] | Switch ON, if level above (Output 10) [4.3573] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3574` | `out10_p1_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 10) [4.3574] | Switch OFF, if level below (Output 10) [4.3574] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3575` | `out10_p1_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 10) [4.3575] | Switch ON, if level below (Output 10) [4.3575] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3576` | `out10_p1_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 10) [4.3576] | Switch OFF, if level above (Output 10) [4.3576] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3577` | `cl_dos_factor` | Dosier-Faktor Cl (H2O2) | Dosing factor Cl (H2O2) | Firmware | number | % | 5 … 100 | 100 | ja | – | – | both |
| `4.3578` | `btc_cal_value` | Tatsächlicher Füllstand (Hand-Messung) | Real water level in balance tank | Firmware | number | cm | 0 … 250 | 100 | ja | – | – | both |
| `4.3579` | `btc_slope` | Steilheit des Füllstandssensors | Level probe sensitivity | Firmware | number | µA/cm | 5.0 … 50.0 | 40.0 | ja | – | – | both |
| `4.3580` | `btc_offset` | Nullpunkt-Verschiebung des Sensors | Level probe offset | Firmware | number | cm | -100 … 100 | 0 | ja | – | – | both |
| `4.3581` | `btc_overflow_on_level` | Starten wenn Füllstand über | Start overflow protection if level above | Firmware | number | cm | 0 … 250 | 80 | ja | – | – | both |
| `4.3582` | `btc_refill_on_level` | Starten wenn Füllstand unter (btc refill on level) | Start replenishment if level below | Firmware | number | cm | 0 … 250 | 40 | ja | – | – | both |
| `4.3583` | `btc_dry_run_on_level` | Starten wenn Füllstand unter (btc dry run on level) | Start dry-run protection if level below | Firmware | number | cm | 0 … 250 | 10 | ja | – | – | both |
| `4.3584` | `btc_overflow_delta` | Stoppen wenn Füllstand gesunken um | Stop overflow protection if level drops by | Firmware | number | cm | 1 … 100 | 10 | ja | – | – | both |
| `4.3585` | `btc_refill_delta` | Stoppen wenn Füllstand gestiegen um (btc refill delta) | Stop replenishment if level rises by | Firmware | number | cm | 1 … 100 | 10 | ja | – | – | both |
| `4.3586` | `btc_dry_run_delta` | Stoppen wenn Füllstand gestiegen um (btc dry run delta) | Stop dry-run protection if level rises by | Firmware | number | cm | 1 … 100 | 10 | ja | – | – | both |
| `4.3587` | `btc_refill_max_on_time` | Sicherheitsstopp nach | Replenishment safety stop after | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3588` | `btc_refill_block_lag_time` | Nachlaufzeit der Blockierung (btc refill block lag time) | Lag time to extend blocking of dosing (btc refill block lag time) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3589` | `current_min_cl_ua` | Min. µA Signal Cl (bei 4mA) | Minimum µA signal Cl (at 4mA) | Firmware | number | µA | 0.0 … 99.99 | 0.0 | ja | – | – | both |
| `4.3590` | `current_max_cl_ua` | Max. µA Signal Cl (bei 20mA) | Maximum µA signal Cl (at 20mA) | Firmware | number | µA | 0.0 … 99.99 | 50.0 | ja | – | – | both |
| `4.3591` | `backwash_btc_trigger_level` | Rückspülung bei Behälter-Füllstand über | Start backwash if level in tank above | Firmware | number | cm | 0 … 250 | 80 | ja | – | – | both |
| `4.3592` | `backwash_btc_min_level` | Behälter vor Rückspülung füllen auf | Fill tank before backwash to | Firmware | number | cm | 0 … 250 | 80 | ja | – | – | both |
| `4.3593` | `backwash_min_interval` | Mindestabstand zwischen Rückspülungen | Minimal interval between backwashes | Firmware | number | days | 0 … 7 | 0 | ja | – | – | both |
| `4.3594` | `pump_pause_after_switching` | Filterpumpenstopp nach dem Schalten | Filter pump stop after switching | Firmware | number | s | 0 … 240 | 5 | ja | – | – | both |
| `4.3595` | `pump_t_antifreeze_on` | Dauerbetrieb wenn Temperatur unter | Continuous operation if temp. below | Firmware | number | °C | -10.0 … 10.0 | 0.0 | ja | – | – | both |
| `4.3596` | `pump_t_antifreeze_interval` | Intervallbetrieb wenn Temperatur unter | Intermittent operation if temp. below | Firmware | number | °C | -10.0 … 10.0 | 4.0 | ja | – | – | both |
| `4.3597` | `out1_p1_t_limit` | Grenzwert (Ausgang 1) [4.3597] | Limit (Output 1) [4.3597] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3598` | `out1_p2_t_limit` | Grenzwert (Ausgang 1) [4.3598] | Limit (Output 1) [4.3598] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3599` | `out1_p3_t_limit` | Grenzwert (Ausgang 1) [4.3599] | Limit (Output 1) [4.3599] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3600` | `out2_p1_t_limit` | Grenzwert (Ausgang 2) [4.3600] | Limit (Output 2) [4.3600] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3601` | `out2_p2_t_limit` | Grenzwert (Ausgang 2) [4.3601] | Limit (Output 2) [4.3601] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3602` | `out2_p3_t_limit` | Grenzwert (Ausgang 2) [4.3602] | Limit (Output 2) [4.3602] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3603` | `out2_p1_max_on_time` | Maximale Einschaltzeit (Ausgang 2) [4.3603] | Max. ON time (Output 2) [4.3603] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3604` | `out2_p2_ext_timer` | Timer für externen Taster (Ausgang 2) [4.3604] | External push button timer (Output 2) [4.3604] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3605` | `out2_p2_switch_delay` | Schaltverzögerung (Ausgang 2) [4.3605] | Switch delay (Output 2) [4.3605] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3606` | `out2_p2_max_on_time` | Maximale Einschaltzeit (Ausgang 2) [4.3606] | Max. ON time (Output 2) [4.3606] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3607` | `out2_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 2) [4.3607] | Switch ON, if level above (Output 2) [4.3607] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3608` | `out2_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 2) [4.3608] | Switch OFF, if level below (Output 2) [4.3608] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3609` | `out2_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 2) [4.3609] | Switch ON, if level below (Output 2) [4.3609] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3610` | `out2_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 2) [4.3610] | Switch OFF, if level above (Output 2) [4.3610] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3611` | `out2_p3_ext_timer` | Timer für externen Taster (Ausgang 2) [4.3611] | External push button timer (Output 2) [4.3611] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3612` | `out2_p3_switch_delay` | Schaltverzögerung (Ausgang 2) [4.3612] | Switch delay (Output 2) [4.3612] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3613` | `out2_p3_max_on_time` | Maximale Einschaltzeit (Ausgang 2) [4.3613] | Max. ON time (Output 2) [4.3613] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3614` | `out2_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 2) [4.3614] | Switch ON, if level above (Output 2) [4.3614] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3615` | `out2_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 2) [4.3615] | Switch OFF, if level below (Output 2) [4.3615] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3616` | `out2_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 2) [4.3616] | Switch ON, if level below (Output 2) [4.3616] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3617` | `out2_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 2) [4.3617] | Switch OFF, if level above (Output 2) [4.3617] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3618` | `out1_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 1) | Lag time to extend blocking of dosing (Output 1) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3619` | `out2_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 2) | Lag time to extend blocking of dosing (Output 2) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3620` | `out3_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 3) | Lag time to extend blocking of dosing (Output 3) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3621` | `out4_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 4) | Lag time to extend blocking of dosing (Output 4) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3622` | `out5_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 5) | Lag time to extend blocking of dosing (Output 5) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3623` | `out7_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 7) | Lag time to extend blocking of dosing (Output 7) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3624` | `out8_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 8) | Lag time to extend blocking of dosing (Output 8) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3625` | `out9_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 9) | Lag time to extend blocking of dosing (Output 9) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3626` | `out10_block_lag_time` | Nachlaufzeit der Blockierung (Ausgang 10) | Lag time to extend blocking of dosing (Output 10) | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3627` | `in1_switch_delay` | Schaltverzögerung (in1 switch delay) | Switch delay (in1 switch delay) | Firmware | number | s | 0 … 600 | 5 | ja | – | – | both |
| `4.3628` | `in1_block_lag_time` | Nachlaufzeit der Blockierung (in1 block lag time) | Lag time to extend blocking of dosing (in1 block lag time) | Firmware | number | min | 0 … 60 | 5 | ja | – | – | both |
| `4.3629` | `in2_switch_delay` | Schaltverzögerung (in2 switch delay) | Switch delay (in2 switch delay) | Firmware | number | s | 0 … 600 | 5 | ja | – | – | both |
| `4.3630` | `in2_block_lag_time` | Nachlaufzeit der Blockierung (in2 block lag time) | Lag time to extend blocking of dosing (in2 block lag time) | Firmware | number | min | 0 … 60 | 5 | ja | – | – | both |
| `4.3631` | `in3_switch_delay` | Schaltverzögerung (in3 switch delay) | Switch delay (in3 switch delay) | Firmware | number | s | 0 … 600 | 5 | ja | – | – | both |
| `4.3632` | `in3_block_lag_time` | Nachlaufzeit der Blockierung (in3 block lag time) | Lag time to extend blocking of dosing (in3 block lag time) | Firmware | number | min | 0 … 60 | 5 | ja | – | – | both |
| `4.3633` | `in4_switch_delay` | Schaltverzögerung (in4 switch delay) | Switch delay (in4 switch delay) | Firmware | number | s | 0 … 600 | 5 | ja | – | – | both |
| `4.3634` | `in4_block_lag_time` | Nachlaufzeit der Blockierung (in4 block lag time) | Lag time to extend blocking of dosing (in4 block lag time) | Firmware | number | min | 0 … 60 | 5 | ja | – | – | both |
| `4.3635` | `flow_alarm_pump_on_delay` | Wartezeit nach Filterpumpe EIN | Waiting time after filter pump ON | Firmware | number | min | 0 … 120 | 0 | ja | – | – | both |
| `4.3636` | `overheating_max_temp` | Maximale Temperatur | Max. temperature | Firmware | number | °C | 3.0 … 50.0 | 32.0 | ja | – | – | both |
| `4.3637` | `out10_p1_t_limit` | Grenzwert (Ausgang 10) [4.3637] | Limit (Output 10) [4.3637] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3638` | `out10_p2_ext_timer` | Timer für externen Taster (Ausgang 10) [4.3638] | External push button timer (Output 10) [4.3638] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3639` | `out10_p2_switch_delay` | Schaltverzögerung (Ausgang 10) [4.3639] | Switch delay (Output 10) [4.3639] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3640` | `out10_p2_max_on_time` | Maximale Einschaltzeit (Ausgang 10) [4.3640] | Max. ON time (Output 10) [4.3640] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3641` | `out10_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 10) [4.3641] | Switch ON, if level above (Output 10) [4.3641] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3642` | `out10_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 10) [4.3642] | Switch OFF, if level below (Output 10) [4.3642] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3643` | `out10_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 10) [4.3643] | Switch ON, if level below (Output 10) [4.3643] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3644` | `out10_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 10) [4.3644] | Switch OFF, if level above (Output 10) [4.3644] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3645` | `out10_p2_t_limit` | Grenzwert (Ausgang 10) [4.3645] | Limit (Output 10) [4.3645] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3646` | `out10_p3_ext_timer` | Timer für externen Taster (Ausgang 10) [4.3646] | External push button timer (Output 10) [4.3646] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3647` | `out10_p3_switch_delay` | Schaltverzögerung (Ausgang 10) [4.3647] | Switch delay (Output 10) [4.3647] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3648` | `out10_p3_max_on_time` | Maximale Einschaltzeit (Ausgang 10) [4.3648] | Max. ON time (Output 10) [4.3648] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3649` | `out10_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 10) [4.3649] | Switch ON, if level above (Output 10) [4.3649] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3650` | `out10_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 10) [4.3650] | Switch OFF, if level below (Output 10) [4.3650] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3651` | `out10_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 10) [4.3651] | Switch ON, if level below (Output 10) [4.3651] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3652` | `out10_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 10) [4.3652] | Switch OFF, if level above (Output 10) [4.3652] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3653` | `out10_p3_t_limit` | Grenzwert (Ausgang 10) [4.3653] | Limit (Output 10) [4.3653] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3654` | `out10_p4_ext_timer` | Timer für externen Taster (Ausgang 10) [4.3654] | External push button timer (Output 10) [4.3654] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3655` | `out10_p4_switch_delay` | Schaltverzögerung (Ausgang 10) [4.3655] | Switch delay (Output 10) [4.3655] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3656` | `out10_p4_max_on_time` | Maximale Einschaltzeit (Ausgang 10) [4.3656] | Max. ON time (Output 10) [4.3656] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3657` | `out10_p4_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 10) [4.3657] | Switch ON, if level above (Output 10) [4.3657] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3658` | `out10_p4_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 10) [4.3658] | Switch OFF, if level below (Output 10) [4.3658] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3659` | `out10_p4_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 10) [4.3659] | Switch ON, if level below (Output 10) [4.3659] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3660` | `out10_p4_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 10) [4.3660] | Switch OFF, if level above (Output 10) [4.3660] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3661` | `out10_p4_t_limit` | Grenzwert (Ausgang 10) [4.3661] | Limit (Output 10) [4.3661] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3662` | `out10_p5_ext_timer` | Timer für externen Taster (Ausgang 10) [4.3662] | External push button timer (Output 10) [4.3662] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3663` | `out10_p5_switch_delay` | Schaltverzögerung (Ausgang 10) [4.3663] | Switch delay (Output 10) [4.3663] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3664` | `out10_p5_max_on_time` | Maximale Einschaltzeit (Ausgang 10) [4.3664] | Max. ON time (Output 10) [4.3664] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3665` | `out10_p5_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 10) [4.3665] | Switch ON, if level above (Output 10) [4.3665] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3666` | `out10_p5_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 10) [4.3666] | Switch OFF, if level below (Output 10) [4.3666] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3667` | `out10_p5_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 10) [4.3667] | Switch ON, if level below (Output 10) [4.3667] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3668` | `out10_p5_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 10) [4.3668] | Switch OFF, if level above (Output 10) [4.3668] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3669` | `out10_p5_t_limit` | Grenzwert (Ausgang 10) [4.3669] | Limit (Output 10) [4.3669] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3670` | `out10_p6_ext_timer` | Timer für externen Taster (Ausgang 10) [4.3670] | External push button timer (Output 10) [4.3670] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3671` | `out10_p6_switch_delay` | Schaltverzögerung (Ausgang 10) [4.3671] | Switch delay (Output 10) [4.3671] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3672` | `out10_p6_max_on_time` | Maximale Einschaltzeit (Ausgang 10) [4.3672] | Max. ON time (Output 10) [4.3672] | Firmware | number | min | 0 … 9999 | 0 | ja | – | – | both |
| `4.3673` | `out10_p6_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 10) [4.3673] | Switch ON, if level above (Output 10) [4.3673] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3674` | `out10_p6_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 10) [4.3674] | Switch OFF, if level below (Output 10) [4.3674] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3675` | `out10_p6_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 10) [4.3675] | Switch ON, if level below (Output 10) [4.3675] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3676` | `out10_p6_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 10) [4.3676] | Switch OFF, if level above (Output 10) [4.3676] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3677` | `out10_p6_t_limit` | Grenzwert (Ausgang 10) [4.3677] | Limit (Output 10) [4.3677] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3678` | `compressor_lead_time` | Vorlaufzeit Kompressor | Compressor lead time | Firmware | number | min | 0.0 … 60.0 | 1.0 | ja | – | – | both |
| `4.3679` | `out3_p1_t_limit` | Grenzwert (Ausgang 3) [4.3679] | Limit (Output 3) [4.3679] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3680` | `out4_p1_t_limit` | Grenzwert (Ausgang 4) [4.3680] | Limit (Output 4) [4.3680] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3681` | `out5_p1_t_limit` | Grenzwert (Ausgang 5) [4.3681] | Limit (Output 5) [4.3681] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3682` | `out6_p1_t_limit` | Grenzwert (Ausgang 6) [4.3682] | Limit (Output 6) [4.3682] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3683` | `out7_p1_t_limit` | Grenzwert (Ausgang 7) [4.3683] | Limit (Output 7) [4.3683] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3684` | `out8_p1_t_limit` | Grenzwert (Ausgang 8) [4.3684] | Limit (Output 8) [4.3684] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3685` | `out9_p1_t_limit` | Grenzwert (Ausgang 9) [4.3685] | Limit (Output 9) [4.3685] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3686` | `out3_p2_ext_timer` | Timer für externen Taster (Ausgang 3) [4.3686] | External push button timer (Output 3) [4.3686] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3687` | `out3_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 3) [4.3687] | Switch ON, if level above (Output 3) [4.3687] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3688` | `out3_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 3) [4.3688] | Switch OFF, if level below (Output 3) [4.3688] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3689` | `out3_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 3) [4.3689] | Switch ON, if level below (Output 3) [4.3689] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3690` | `out3_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 3) [4.3690] | Switch OFF, if level above (Output 3) [4.3690] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3691` | `out3_p2_t_limit` | Grenzwert (Ausgang 3) [4.3691] | Limit (Output 3) [4.3691] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3692` | `out3_p2_switch_delay` | Schaltverzögerung (Ausgang 3) [4.3692] | Switch delay (Output 3) [4.3692] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3693` | `out3_p3_ext_timer` | Timer für externen Taster (Ausgang 3) [4.3693] | External push button timer (Output 3) [4.3693] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3694` | `out3_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 3) [4.3694] | Switch ON, if level above (Output 3) [4.3694] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3695` | `out3_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 3) [4.3695] | Switch OFF, if level below (Output 3) [4.3695] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3696` | `out3_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 3) [4.3696] | Switch ON, if level below (Output 3) [4.3696] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3697` | `out3_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 3) [4.3697] | Switch OFF, if level above (Output 3) [4.3697] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3698` | `out3_p3_t_limit` | Grenzwert (Ausgang 3) [4.3698] | Limit (Output 3) [4.3698] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3699` | `out3_p3_switch_delay` | Schaltverzögerung (Ausgang 3) [4.3699] | Switch delay (Output 3) [4.3699] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3700` | `out4_p2_ext_timer` | Timer für externen Taster (Ausgang 4) [4.3700] | External push button timer (Output 4) [4.3700] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3701` | `out4_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 4) [4.3701] | Switch ON, if level above (Output 4) [4.3701] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3702` | `out4_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 4) [4.3702] | Switch OFF, if level below (Output 4) [4.3702] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3703` | `out4_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 4) [4.3703] | Switch ON, if level below (Output 4) [4.3703] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3704` | `out4_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 4) [4.3704] | Switch OFF, if level above (Output 4) [4.3704] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3705` | `out4_p2_t_limit` | Grenzwert (Ausgang 4) [4.3705] | Limit (Output 4) [4.3705] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3706` | `out4_p2_switch_delay` | Schaltverzögerung (Ausgang 4) [4.3706] | Switch delay (Output 4) [4.3706] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3707` | `out4_p3_ext_timer` | Timer für externen Taster (Ausgang 4) [4.3707] | External push button timer (Output 4) [4.3707] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3708` | `out4_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 4) [4.3708] | Switch ON, if level above (Output 4) [4.3708] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3709` | `out4_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 4) [4.3709] | Switch OFF, if level below (Output 4) [4.3709] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3710` | `out4_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 4) [4.3710] | Switch ON, if level below (Output 4) [4.3710] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3711` | `out4_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 4) [4.3711] | Switch OFF, if level above (Output 4) [4.3711] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3712` | `out4_p3_t_limit` | Grenzwert (Ausgang 4) [4.3712] | Limit (Output 4) [4.3712] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3713` | `out4_p3_switch_delay` | Schaltverzögerung (Ausgang 4) [4.3713] | Switch delay (Output 4) [4.3713] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3714` | `out5_p2_ext_timer` | Timer für externen Taster (Ausgang 5) [4.3714] | External push button timer (Output 5) [4.3714] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3715` | `out5_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 5) [4.3715] | Switch ON, if level above (Output 5) [4.3715] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3716` | `out5_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 5) [4.3716] | Switch OFF, if level below (Output 5) [4.3716] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3717` | `out5_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 5) [4.3717] | Switch ON, if level below (Output 5) [4.3717] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3718` | `out5_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 5) [4.3718] | Switch OFF, if level above (Output 5) [4.3718] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3719` | `out5_p2_t_limit` | Grenzwert (Ausgang 5) [4.3719] | Limit (Output 5) [4.3719] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3720` | `out5_p2_switch_delay` | Schaltverzögerung (Ausgang 5) [4.3720] | Switch delay (Output 5) [4.3720] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3721` | `out5_p3_ext_timer` | Timer für externen Taster (Ausgang 5) [4.3721] | External push button timer (Output 5) [4.3721] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3722` | `out5_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 5) [4.3722] | Switch ON, if level above (Output 5) [4.3722] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3723` | `out5_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 5) [4.3723] | Switch OFF, if level below (Output 5) [4.3723] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3724` | `out5_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 5) [4.3724] | Switch ON, if level below (Output 5) [4.3724] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3725` | `out5_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 5) [4.3725] | Switch OFF, if level above (Output 5) [4.3725] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3726` | `out5_p3_t_limit` | Grenzwert (Ausgang 5) [4.3726] | Limit (Output 5) [4.3726] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3727` | `out5_p3_switch_delay` | Schaltverzögerung (Ausgang 5) [4.3727] | Switch delay (Output 5) [4.3727] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3728` | `out6_p2_ext_timer` | Timer für externen Taster (Ausgang 6) [4.3728] | External push button timer (Output 6) [4.3728] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3729` | `out6_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 6) [4.3729] | Switch ON, if level above (Output 6) [4.3729] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3730` | `out6_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 6) [4.3730] | Switch OFF, if level below (Output 6) [4.3730] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3731` | `out6_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 6) [4.3731] | Switch ON, if level below (Output 6) [4.3731] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3732` | `out6_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 6) [4.3732] | Switch OFF, if level above (Output 6) [4.3732] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3733` | `out6_p2_t_limit` | Grenzwert (Ausgang 6) [4.3733] | Limit (Output 6) [4.3733] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3734` | `out6_p2_switch_delay` | Schaltverzögerung (Ausgang 6) [4.3734] | Switch delay (Output 6) [4.3734] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3735` | `out6_p3_ext_timer` | Timer für externen Taster (Ausgang 6) [4.3735] | External push button timer (Output 6) [4.3735] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3736` | `out6_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 6) [4.3736] | Switch ON, if level above (Output 6) [4.3736] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3737` | `out6_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 6) [4.3737] | Switch OFF, if level below (Output 6) [4.3737] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3738` | `out6_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 6) [4.3738] | Switch ON, if level below (Output 6) [4.3738] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3739` | `out6_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 6) [4.3739] | Switch OFF, if level above (Output 6) [4.3739] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3740` | `out6_p3_t_limit` | Grenzwert (Ausgang 6) [4.3740] | Limit (Output 6) [4.3740] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3741` | `out6_p3_switch_delay` | Schaltverzögerung (Ausgang 6) [4.3741] | Switch delay (Output 6) [4.3741] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3742` | `out7_p2_ext_timer` | Timer für externen Taster (Ausgang 7) [4.3742] | External push button timer (Output 7) [4.3742] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3743` | `out7_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 7) [4.3743] | Switch ON, if level above (Output 7) [4.3743] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3744` | `out7_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 7) [4.3744] | Switch OFF, if level below (Output 7) [4.3744] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3745` | `out7_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 7) [4.3745] | Switch ON, if level below (Output 7) [4.3745] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3746` | `out7_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 7) [4.3746] | Switch OFF, if level above (Output 7) [4.3746] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3747` | `out7_p2_t_limit` | Grenzwert (Ausgang 7) [4.3747] | Limit (Output 7) [4.3747] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3748` | `out7_p2_switch_delay` | Schaltverzögerung (Ausgang 7) [4.3748] | Switch delay (Output 7) [4.3748] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3749` | `out7_p3_ext_timer` | Timer für externen Taster (Ausgang 7) [4.3749] | External push button timer (Output 7) [4.3749] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3750` | `out7_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 7) [4.3750] | Switch ON, if level above (Output 7) [4.3750] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3751` | `out7_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 7) [4.3751] | Switch OFF, if level below (Output 7) [4.3751] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3752` | `out7_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 7) [4.3752] | Switch ON, if level below (Output 7) [4.3752] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3753` | `out7_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 7) [4.3753] | Switch OFF, if level above (Output 7) [4.3753] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3754` | `out7_p3_t_limit` | Grenzwert (Ausgang 7) [4.3754] | Limit (Output 7) [4.3754] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3755` | `out7_p3_switch_delay` | Schaltverzögerung (Ausgang 7) [4.3755] | Switch delay (Output 7) [4.3755] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3756` | `out8_p2_ext_timer` | Timer für externen Taster (Ausgang 8) [4.3756] | External push button timer (Output 8) [4.3756] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3757` | `out8_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 8) [4.3757] | Switch ON, if level above (Output 8) [4.3757] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3758` | `out8_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 8) [4.3758] | Switch OFF, if level below (Output 8) [4.3758] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3759` | `out8_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 8) [4.3759] | Switch ON, if level below (Output 8) [4.3759] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3760` | `out8_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 8) [4.3760] | Switch OFF, if level above (Output 8) [4.3760] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3761` | `out8_p2_t_limit` | Grenzwert (Ausgang 8) [4.3761] | Limit (Output 8) [4.3761] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3762` | `out8_p2_switch_delay` | Schaltverzögerung (Ausgang 8) [4.3762] | Switch delay (Output 8) [4.3762] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3763` | `out8_p3_ext_timer` | Timer für externen Taster (Ausgang 8) [4.3763] | External push button timer (Output 8) [4.3763] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3764` | `out8_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 8) [4.3764] | Switch ON, if level above (Output 8) [4.3764] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3765` | `out8_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 8) [4.3765] | Switch OFF, if level below (Output 8) [4.3765] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3766` | `out8_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 8) [4.3766] | Switch ON, if level below (Output 8) [4.3766] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3767` | `out8_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 8) [4.3767] | Switch OFF, if level above (Output 8) [4.3767] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3768` | `out8_p3_t_limit` | Grenzwert (Ausgang 8) [4.3768] | Limit (Output 8) [4.3768] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3769` | `out8_p3_switch_delay` | Schaltverzögerung (Ausgang 8) [4.3769] | Switch delay (Output 8) [4.3769] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3770` | `out9_p2_ext_timer` | Timer für externen Taster (Ausgang 9) [4.3770] | External push button timer (Output 9) [4.3770] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3771` | `out9_p2_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 9) [4.3771] | Switch ON, if level above (Output 9) [4.3771] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3772` | `out9_p2_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 9) [4.3772] | Switch OFF, if level below (Output 9) [4.3772] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3773` | `out9_p2_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 9) [4.3773] | Switch ON, if level below (Output 9) [4.3773] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3774` | `out9_p2_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 9) [4.3774] | Switch OFF, if level above (Output 9) [4.3774] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3775` | `out9_p2_t_limit` | Grenzwert (Ausgang 9) [4.3775] | Limit (Output 9) [4.3775] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3776` | `out9_p2_switch_delay` | Schaltverzögerung (Ausgang 9) [4.3776] | Switch delay (Output 9) [4.3776] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3777` | `out9_p3_ext_timer` | Timer für externen Taster (Ausgang 9) [4.3777] | External push button timer (Output 9) [4.3777] | Firmware | number | min | 1 … 720 | 5 | ja | – | – | both |
| `4.3778` | `out9_p3_cl_combined_on_level` | Einschalten, wenn Wert über (Ausgang 9) [4.3778] | Switch ON, if level above (Output 9) [4.3778] | Firmware | number | mg/l | 0.1 … 2.5 | 0.6 | ja | – | – | both |
| `4.3779` | `out9_p3_cl_combined_off_level` | Ausschalten, wenn Wert unter (Ausgang 9) [4.3779] | Switch OFF, if level below (Output 9) [4.3779] | Firmware | number | mg/l | 0.05 … 2.4 | 0.2 | ja | – | – | both |
| `4.3780` | `out9_p3_cl_free_on_level` | Einschalten, wenn Wert unter (Ausgang 9) [4.3780] | Switch ON, if level below (Output 9) [4.3780] | Firmware | number | mg/l | 0.1 … 5.0 | 0.5 | ja | – | – | both |
| `4.3781` | `out9_p3_cl_free_off_level` | Ausschalten, wenn Wert über (Ausgang 9) [4.3781] | Switch OFF, if level above (Output 9) [4.3781] | Firmware | number | mg/l | 0.2 … 4.9 | 1.0 | ja | – | – | both |
| `4.3782` | `out9_p3_t_limit` | Grenzwert (Ausgang 9) [4.3782] | Limit (Output 9) [4.3782] | Firmware | number | °C | -10.0 … 99.9 | 4.0 | ja | – | – | both |
| `4.3783` | `out9_p3_switch_delay` | Schaltverzögerung (Ausgang 9) [4.3783] | Switch delay (Output 9) [4.3783] | Firmware | number | s | 0 … 600 | 0 | ja | – | – | both |
| `4.3784` | `backwash_block_lag_time` | Nachlaufzeit der Blockierung (backwash block lag time) | Lag time to extend blocking of dosing (backwash block lag time) | Firmware | number | min | 0 … 60 | 5 | ja | – | – | both |
| `4.3785` | `backwash_in_trigger_delay` | Schaltverzögerung (backwash in trigger delay) | Switch delay (backwash in trigger delay) | Firmware | number | s | 0 … 600 | 5 | ja | – | – | both |
| `4.3786` | `backwash_btc_trigger_delay` | Schaltverzögerung (backwash btc trigger delay) | Switch delay (backwash btc trigger delay) | Firmware | number | s | 0 … 600 | 5 | ja | – | – | both |
| `4.3787` | `backwash_btc_trigger_delta` | Mindestabfall für neue Rückspülung | Allow new backwash if level drops by | Firmware | number | cm | 1 … 50 | 10 | ja | – | – | both |
| `4.4001` | `ph` | pH (ph) | pH (ph) | Firmware | sensor | pH | 0.0 … 9.99 | 7.25 | – | ja | ja | both |
| `4.4002` | `ph_cal_var` | Aktueller Messwert pH (ph cal var) | Current Value pH (ph cal var) | Firmware | sensor | pH | 0.0 … 9.99 | 7.2 | – | – | – | both |
| `4.4003` | `ph_upper_cal_var` | Aktueller Messwert pH (ph upper cal var) | Current Value pH (ph upper cal var) | Firmware | sensor | pH | 0.0 … 9.99 | 9.0 | – | – | – | both |
| `4.4004` | `ph_lower_cal_var` | Aktueller Messwert pH (ph lower cal var) | Current Value pH (ph lower cal var) | Firmware | sensor | pH | 0.0 … 9.99 | 7.0 | – | – | – | both |
| `4.4005` | `ph_cal_signal` | Aktuelles Messsignal pH (ph cal signal) | Current Signal pH (ph cal signal) | Firmware | sensor | mV | -500 … 500 | 0 | – | – | – | both |
| `4.4006` | `ph_upper_cal_signal` | Aktuelles Messsignal pH (ph upper cal signal) | Current Signal pH (ph upper cal signal) | Firmware | sensor | mV | -500 … 500 | -120 | – | – | – | both |
| `4.4007` | `ph_lower_cal_signal` | Aktuelles Messsignal pH (ph lower cal signal) | Current Signal pH (ph lower cal signal) | Firmware | sensor | mV | -500 … 500 | 0 | – | – | – | both |
| `4.4008` | `cl` | Cl (cl) | Cl (cl) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.6 | – | ja | ja | both |
| `4.4009` | `cl_cal_var` | Aktueller Messwert Chlor (cl cal var) | Current Value Chlorine (cl cal var) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.65 | – | – | – | both |
| `4.4010` | `cl_upper_cal_var` | Aktueller Messwert Chlor (cl upper cal var) | Current Value Chlorine (cl upper cal var) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.65 | – | – | – | both |
| `4.4011` | `cl_lower_cal_var` | Aktueller Messwert Chlor (cl lower cal var) | Current Value Chlorine (cl lower cal var) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.0 | – | – | – | both |
| `4.4012` | `cl_cal_signal` | Aktuelles Messsignal Chlor (cl cal signal) | Current Signal Chlorine (cl cal signal) | Firmware | sensor | µA | 0.0 … 2.0 | 0.36 | – | – | – | both |
| `4.4013` | `cl_upper_cal_signal` | Aktuelles Messsignal Chlor (cl upper cal signal) | Current Signal Chlorine (cl upper cal signal) | Firmware | sensor | µA | 0.0 … 2.0 | 0.36 | – | – | – | both |
| `4.4014` | `cl_lower_cal_signal` | Aktuelles Messsignal Chlor (cl lower cal signal) | Current Signal Chlorine (cl lower cal signal) | Firmware | sensor | µA | 0.0 … 2.0 | 0.1 | – | – | – | both |
| `4.4015` | `br` | Brom | Bromine | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.6 | – | ja | ja | both |
| `4.4016` | `br_cal_var` | Aktueller Messwert Brom (br cal var) | Current Value Bromine (br cal var) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.65 | – | – | – | both |
| `4.4017` | `br_upper_cal_var` | Aktueller Messwert Brom (br upper cal var) | Current Value Bromine (br upper cal var) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.65 | – | – | – | both |
| `4.4018` | `br_lower_cal_var` | Aktueller Messwert Brom (br lower cal var) | Current Value Bromine (br lower cal var) | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.0 | – | – | – | both |
| `4.4019` | `br_cal_signal` | Aktuelles Messsignal Brom (br cal signal) | Current Signal Bromine (br cal signal) | Firmware | sensor | µA | 0.0 … 2.0 | 0.36 | – | – | – | both |
| `4.4020` | `br_upper_cal_signal` | Aktuelles Messsignal Brom (br upper cal signal) | Current Signal Bromine (br upper cal signal) | Firmware | sensor | µA | 0.0 … 2.0 | 0.36 | – | – | – | both |
| `4.4021` | `br_lower_cal_signal` | Aktuelles Messsignal Brom (br lower cal signal) | Current Signal Bromine (br lower cal signal) | Firmware | sensor | µA | 0.0 … 2.0 | 0.1 | – | – | – | both |
| `4.4022` | `redox` | Redox | Redox | Firmware | sensor | mV | 0 … 999 | 640 | – | ja | ja | both |
| `4.4023` | `mv_cal_var` | Aktueller Messwert mV (Redox) | Current Value mV | Firmware | sensor | mV | 0 … 999 | 650 | – | – | – | both |
| `4.4024` | `o2` | O2 (BayroSoft) | O2 (BayroSoft) | Firmware | sensor | l | 0.0 … 10.0 | 1.5 | – | ja | ja | both |
| `4.4025` | `o2_current_dos_total` | Gesamtmenge | Total amount | Firmware | sensor | l | 0.0 … 10.0 | 1.5 | – | – | – | both |
| `4.4026` | `o2_current_dos_rest` | Restmenge | Rem. amount | Firmware | sensor | l | 0.0 … 10.0 | 1.5 | – | – | – | both |
| `4.4027` | `o2_dosed_amount` | O2 dosierte Menge | O2 dosed amount | Firmware | sensor | l | 0.0 … 10.0 | 0.0 | – | ja | ja | both |
| `4.4028` | `o2_remaining_time` | Restzeit (o2 remaining time) | Remaining Time (o2 remaining time) | Firmware | sensor | min | 0 … 100 | 15 | – | – | – | both |
| `4.4029` | `o2_t_1` | Temperatur-Mittelwert (1/3) | Average Temp. 1/3 | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4030` | `o2_t_2` | Temperatur-Mittelwert (2/3) | Average Temp. 2/3 | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4031` | `o2_t_3` | Temperatur-Mittelwert (3/3) | Average Temp. 3/3 | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4032` | `o2_t_week` | Temperatur-Mittelwert Woche | Average Temp. Week | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4033` | `t1` | T1 | T1 | Firmware | sensor | °C | -20.0 … 50.0 | 25.0 | – | ja | ja | both |
| `4.4034` | `t1_cal_var` | Aktuelle Temperatur T1 | Current value T1 | Firmware | sensor | °C | -20.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4035` | `ph_dos_rate` | Dosierleistung pH | Dosing Rate | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4036` | `cl_dos_rate` | Dosierleistung Chlor | Dosing Rate Chlorine | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4037` | `mv_dos_rate` | Dosierleistung mV | Dosing Rate mV | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4038` | `o2_dos_rate` | Dosierleistung O2 (BayroSoft) | Dosing Rate O2 (BayroSoft) | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4039` | `al_delay_time` | Einschaltverzögerung (Restdauer) | Start Delay (al delay time) | Firmware | sensor | min | 1 … 30 | 5 | – | – | – | both |
| `4.4040` | `ph_manual_dos_remaining_time` | Restzeit (ph manual dos remaining time) | Remaining Time (ph manual dos remaining time) | Firmware | sensor | min | 1 … 240 | 60 | – | – | – | both |
| `4.4041` | `ph_manual_dosed_amount` | Dosierte Menge (ph manual dosed amount) | Dosed amount (ph manual dosed amount) | Firmware | sensor | l | 0.1 … 10.0 | 0.0 | – | – | – | both |
| `4.4042` | `cl_manual_dos_remaining_time` | Restzeit (cl manual dos remaining time) | Remaining Time (cl manual dos remaining time) | Firmware | sensor | min | 1 … 240 | 60 | – | – | – | both |
| `4.4043` | `cl_manual_dosed_amount` | Dosierte Menge (cl manual dosed amount) | Dosed amount (cl manual dosed amount) | Firmware | sensor | l | 0.1 … 10.0 | 0.0 | – | – | – | both |
| `4.4044` | `mv_manual_dos_remaining_time` | Restzeit (mv manual dos remaining time) | Remaining Time (mv manual dos remaining time) | Firmware | sensor | min | 1 … 240 | 60 | – | – | – | both |
| `4.4045` | `mv_manual_dosed_amount` | Dosierte Menge (mv manual dosed amount) | Dosed amount (mv manual dosed amount) | Firmware | sensor | l | 0.1 … 10.0 | 0.0 | – | – | – | both |
| `4.4046` | `pc_level` | Empfangspegel | Reception Level | Firmware | sensor | % | 0 … 100 | 50 | – | – | – | both |
| `4.4047` | `bat` | Batterie | Battery | Firmware | sensor | V | 0.0 … 5.0 | 3.2 | – | ja | ja | both |
| `4.4048` | `hw_cal_ph_6` | pH 6.00 | pH 6.00 | Firmware | sensor | pH | 0.0 … 9.99 | 6.0 | – | – | – | both |
| `4.4049` | `hw_cal_ph_7` | pH 7.00 | pH 7.00 | Firmware | sensor | pH | 0.0 … 9.99 | 7.0 | – | – | – | both |
| `4.4050` | `hw_cal_ph_8` | pH 8.00 | pH 8.00 | Firmware | sensor | pH | 0.0 … 9.99 | 8.0 | – | – | – | both |
| `4.4051` | `hw_cal_mv_600` | mV 600 | mV 600 | Firmware | sensor | mV | 0 … 999 | 600 | – | – | – | both |
| `4.4052` | `hw_cal_mv_700` | mV 700 | mV 700 | Firmware | sensor | mV | 0 … 999 | 700 | – | – | – | both |
| `4.4053` | `hw_cal_mv_800` | mV 800 | mV 800 | Firmware | sensor | mV | 0 … 999 | 800 | – | – | – | both |
| `4.4054` | `hw_cal_cl1_0` | Cl x1 1.00 | Cl x1 1.00 | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.0 | – | – | – | both |
| `4.4055` | `hw_cal_cl1_1` | Cl x1 2.00 | Cl x1 2.00 | Firmware | sensor | mg/l | 0.0 … 9.99 | 1.0 | – | – | – | both |
| `4.4056` | `hw_cal_cl1_2` | Cl x1 3.00 | Cl x1 3.00 | Firmware | sensor | mg/l | 0.0 … 9.99 | 2.0 | – | – | – | both |
| `4.4057` | `hw_cal_cl10_0` | Cl x10 1.00 | Cl x10 1.00 | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.0 | – | – | – | both |
| `4.4058` | `hw_cal_cl10_1` | Cl x10 2.00 | Cl x10 2.00 | Firmware | sensor | mg/l | 0.0 … 9.99 | 1.0 | – | – | – | both |
| `4.4059` | `hw_cal_cl10_2` | Cl x10 3.00 | Cl x10 3.00 | Firmware | sensor | mg/l | 0.0 … 9.99 | 2.0 | – | – | – | both |
| `4.4060` | `hw_cal_t1_0` | T1 25.0 (1000 Ohm) | T1 25.0 (1000 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 0.0 | – | – | – | both |
| `4.4061` | `hw_cal_t1_25` | T1 37.0 (1100 Ohm) | T1 37.0 (1100 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4062` | `hw_cal_t1_50` | T1 50.0 (1200 Ohm) | T1 50.0 (1200 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 50.0 | – | – | – | both |
| `4.4063` | `hw_cal_t2_0` | T2 25.0 (1000 Ohm) | T2 25.0 (1000 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 0.0 | – | – | – | both |
| `4.4064` | `hw_cal_t2_25` | T2 37.0 (1100 Ohm) | T2 37.0 (1100 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4065` | `hw_cal_t2_50` | T2 50.0 (1200 Ohm) | T2 50.0 (1200 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 50.0 | – | – | – | both |
| `4.4066` | `hw_cal_t3_0` | T3 25.0 (1000 Ohm) | T3 25.0 (1000 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 0.0 | – | – | – | both |
| `4.4067` | `hw_cal_t3_25` | T3 37.0 (1100 Ohm) | T3 37.0 (1100 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4068` | `hw_cal_t3_50` | T3 50.0 (1200 Ohm) | T3 50.0 (1200 Ohm) | Firmware | sensor | °C | 10.0 … 50.0 | 50.0 | – | – | – | both |
| `4.4069` | `t2` | Temperatur T2 | Temperature T2 | Firmware | sensor | °C | -20.0 … 50.0 | 25.0 | – | ja | ja | both |
| `4.4070` | `t2_cal_var` | Aktuelle Temperatur T2 | Current value T2 | Firmware | sensor | °C | -20.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4071` | `t3` | Temperatur T3 | Temperature T3 | Firmware | sensor | °C | -20.0 … 99.9 | 25.0 | – | ja | ja | both |
| `4.4072` | `t3_cal_var` | Aktuelle Temperatur T3 | Current value T3 | Firmware | sensor | °C | -20.0 … 99.9 | 25.0 | – | – | – | both |
| `4.4073` | `cl1` | Akt. Messwert Cl x1 | Current Value Chlorine x1 | Firmware | sensor | mg/l | 0.0 … 9.99 | 0.65 | – | – | – | both |
| `4.4074` | `cl1_cal_signal` | Akt. Messsignal Cl x1 | Current Signal Chlorine x1 | Firmware | sensor | µA | 0.0 … 2.0 | 0.36 | – | – | – | both |
| `4.4075` | `cond` | Leitfähigkeit | Conductivity | Firmware | sensor | mS/cm | 0.0 … 20.0 | 5.0 | – | ja | ja | both |
| `4.4076` | `cond_cal_signal` | Aktuelles Messsignal Leitfähigkeit | Current Signal Conductivity | Firmware | sensor | mA | 0.0 … 20.0 | 0.0 | – | – | – | both |
| `4.4077` | `o2_current` | O2 (o2 current) | O2 (o2 current) | Firmware | sensor | l | 0.0 … 99.9 | 2.0 | – | – | – | both |
| `4.4078` | `mode_out1` | Betriebsart OUT 1 | Operation mode OUT 1 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4079` | `mode_out2` | Betriebsart OUT 2 | Operation mode OUT 2 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4080` | `mode_out3` | Betriebsart OUT 3 | Operation mode OUT 3 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4081` | `mode_out4` | Betriebsart OUT 4 | Operation mode OUT 4 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4082` | `mode_flockmatic` | Betriebsart Flockmatic (mode flockmatic) | Operation mode Flockmatic | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4083` | `mode_filter_pump` | Betriebsart Filterpumpe (mode filter pump) | Operation mode Filter pump | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4084` | `mode_eco_mode` | Betriebsart Eco-Betrieb (mode eco mode) | Operation mode Eco mode | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4085` | `mode_heating` | Betriebsart Heizung | Operation mode Heating | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4086` | `mode_solar` | Betriebsart Solar | Operation mode Solar | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4087` | `mode_electrolysis` | Betriebsart Salz-Elektrolyse (mode electrolysis) | Operation mode Salt electrolysis | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4088` | `status_out1` | Status OUT 1 | Status OUT 1 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4089` | `status_out2` | Status OUT 2 | Status OUT 2 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4090` | `status_out3` | Status OUT 3 | Status OUT 3 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4091` | `status_out4` | Status OUT 4 | Status OUT 4 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4092` | `status_flockmatic` | Status Flockmatic | Status Flockmatic | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4093` | `status_filter_pump` | Status Filterpumpe | Status filter pump | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4094` | `status_eco_mode` | Status Eco-Betrieb | Status Eco mode | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4095` | `status_heating` | Status Heizung | Status heating | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4096` | `status_solar` | Status Solar | Status solar | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4097` | `status_electrolysis` | Status Salz-Elektrolyse | Status salt electrolysis | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4098` | `software_update_progress` | Fortschritt des Kopiervorgangs | Progress of the copy process | Firmware | sensor | % | 0.0 … 100.0 | 0.0 | – | – | – | both |
| `4.4099` | `mv_dos_rate_cl` | Dosierleistung mV (Chlor) | Dosing Rate mV (chlorine) | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4100` | `mv_dos_rate_br` | Dosierleistung mV (Brom) | Dosing Rate mV (bromine) | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4101` | `br_dos_rate` | Dosierleistung Brom (br dos rate) | Dosing Rate Bromine | Firmware | sensor | % | 0 … 100 | 0 | – | – | – | both |
| `4.4102` | `t` | T | T | Firmware | sensor | °C | -20.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4103` | `t_cal_var` | Aktuelle Temperatur T | Current Temperature T | Firmware | sensor | °C | -20.0 … 50.0 | 25.0 | – | – | – | both |
| `4.4104` | `o2_dosed_amount_scale` | Dosierte Menge (o2 dosed amount scale) | Dosed amount (o2 dosed amount scale) | Firmware | sensor | l | 0.0 … 10.0 | 0.0 | – | – | – | both |
| `4.4105` | `clt_cal_signal` | Aktuelles Messsignal Gesamtchlor | Current Signal Total Chlorine | Firmware | sensor | mA | 0.0 … 200.0 | 7.2 | – | – | – | both |
| `4.4106` | `clt` | Gesamtchlor | Total chlorine | Firmware | sensor | mg/l | 0.0 … 10.0 | 0.7 | – | ja | ja | both |
| `4.4107` | `clt_cal_var` | Aktueller Messwert Gesamtchlor | Current Value Total Chlorine | Firmware | sensor | mg/l | 0.0 … 10.0 | 0.7 | – | – | – | both |
| `4.4108` | `clc` | CLC-Modul | CLC module | abgeleitet | sensor | mg/l | 0.0 … 10.0 | 0.2 | – | ja | ja | both |
| `4.4109` | `cl_act` | Aktives Chlor | Active chlorine | Firmware | sensor | mg/l | 0.0 … 10.0 | 0.6 | – | ja | ja | both |
| `4.4110` | `mode_out5` | Betriebsart OUT 5 | Operation mode OUT 5 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4111` | `status_out5` | Status OUT 5 | Status OUT 5 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4112` | `mode_out6` | Betriebsart OUT 6 | Operation mode OUT 6 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4113` | `status_out6` | Status OUT 6 | Status OUT 6 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4114` | `mode_out7` | Betriebsart OUT 7 | Operation mode OUT 7 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4115` | `status_out7` | Status OUT 7 | Status OUT 7 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4116` | `mode_out8` | Betriebsart OUT 8 | Operation mode OUT 8 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4117` | `status_out8` | Status OUT 8 | Status OUT 8 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4118` | `mode_out9` | Betriebsart OUT 9 | Operation mode OUT 9 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4119` | `status_out9` | Status OUT 9 | Status OUT 9 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4120` | `mode_out10` | Betriebsart OUT 10 | Operation mode OUT 10 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4121` | `status_out10` | Status OUT 10 | Status OUT 10 | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4122` | `mode_salt_level` | Betriebsart salt level | Operation mode salt level | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4123` | `status_salt_level` | Status salt level | Status salt level | Firmware | sensor |  | 0 … 4 | 0 | – | – | – | both |
| `4.4124` | `salt_level` | Salzgehalt | Salt level | Firmware | sensor | g/l | 0.0 … 15.0 | 3.0 | – | ja | ja | both |
| `4.4125` | `salt_amount` | Fehlende Salzmenge | Missing salt amount for desired level | Firmware | sensor | kg | 0 … 200 | 0 | – | – | – | both |
| `4.4126` | `sig_plugin0` | Signal Plugin 0 | Signal Plugin 0 | Firmware | sensor | mV | 0 … 3300 | 0 | – | – | – | both |
| `4.4127` | `sig_plugin1` | Signal Plugin 1 | Signal Plugin 1 | Firmware | sensor | mV | 0 … 3300 | 0 | – | – | – | both |
| `4.4128` | `sig_plugin2` | Signal Plugin 2 | Signal Plugin 2 | Firmware | sensor | mV | 0 … 3300 | 0 | – | – | – | both |
| `4.4129` | `btc_level` | Schwallwasserbehälter Füllstand | Balance tank level | Firmware | sensor | cm | 0 … 200 | 50 | – | ja | ja | both |
| `4.4130` | `btc_cal_var` | Aktuell gemessener Füllstand (btc cal var) | Measured water level (btc cal var) | Firmware | sensor | cm | 0 … 200 | 50 | – | – | – | both |
| `4.4131` | `btc_cal_signal` | Aktuelles Signal vom Füllstandssensor | Current level probe signal | Firmware | sensor | mA | 0.0 … 2.0 | 4.5 | – | – | – | both |
| `4.4132` | `no_of_active_alarms` | Anzahl aktiver Alarme | Number of active alarms | Firmware | sensor |  | 0 … 100 | 0 | – | ja | ja | both |
| `4.4133` | `mqtt_test_messages` | MQTT-Testnachrichten | MQTT test messages | abgeleitet | sensor |  | 0 … 20 | 0 | – | ja | ja | both |
| `5.5001` | `al_cfg_quitt_flow_analyt` | Quittierung Flow-Alarm (al cfg quitt flow analyt) | Acknowledge Flow Alarm (al cfg quitt flow analyt) | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5002` | `al_cfg_quitt_flow_pm` | Quittierung Flow-Alarm (al cfg quitt flow pm) | Acknowledge Flow Alarm (al cfg quitt flow pm) | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5003` | `al_cfg_dos_at_level_alarm` | Dosierung bei Niveau-Alarm | Dosing at Level Alarm | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5004` | `al_cfg_level_ph_pm` | Niveau-Alarm pH (al cfg level ph pm) | Level Alarm pH (al cfg level ph pm) | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5005` | `al_cfg_level_ph_analyt` | Niveau-Alarm pH (al cfg level ph analyt) | Level Alarm pH (al cfg level ph analyt) | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5006` | `al_cfg_level_cl` | Niveau-Alarm Chlor | Level Alarm Chlorine | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5007` | `al_cfg_level_br` | Niveau-Alarm Brom | Level Alarm bromine | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5008` | `al_cfg_level_mv_cl` | Niveau-Alarm Redox (Chlor) | Level Alarm mV/Chlorine | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5009` | `al_cfg_level_mv_br` | Niveau-Alarm Redox (Brom) | Level Alarm mV/Bromine | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5010` | `al_cfg_level_o2` | Niveau-Alarm O2 (BayroSoft) | Level Alarm O2 | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5011` | `al_cfg_sound_flow_pm` | Akust. Signal bei Flow-Alarm (al cfg sound flow pm) | Acoustic signal for flow alarm (al cfg sound flow pm) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5012` | `al_cfg_sound_flow_analyt` | Akust. Signal bei Flow-Alarm (al cfg sound flow analyt) | Acoustic signal for flow alarm (al cfg sound flow analyt) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5013` | `al_cfg_sound_level` | Akust. Signal bei Niveau-Alarm | Acoustic signal for level alarm | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5014` | `al_cfg_sound_others` | Akust. Signal bei sonstigen Alarmen | Acoustic signal for other alarms | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5015` | `flow_ds_active` | Druckschalter Umwälzung an IN1 [6] | Pressure switch circulation at IN1 [6] | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5016` | `sound_service_msg` | Akust. Signal bei Service-Meldungen | Acoustic signal for Service Messages | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5017` | `ph_op_mode` | Betriebsart pH | Operation Mode pH | Firmware | select |  |  | 7002 | ja | ja | ja | both |
| `5.5018` | `cl_op_mode` | Betriebsart Chlor | Operation Mode Chlorine | Firmware | select |  |  | 7002 | ja | ja | ja | both |
| `5.5019` | `br_op_mode` | Betriebsart Brom | Operation Mode Bromine | Firmware | select |  |  | 7002 | ja | ja | ja | both |
| `5.5020` | `mv_op_mode` | Betriebsart Redox (mV) | Operation Mode Redox (mV) | Firmware | select |  |  | 7002 | ja | ja | ja | both |
| `5.5021` | `o2_op_mode` | Betriebsart O2 (BayroSoft) | Operation Mode O2 (Bayrosoft) | Firmware | select |  |  | 7002 | ja | ja | ja | both |
| `5.5022` | `ph_dos_config` | Dosierrichtung pH (ph dos config) | Dosing Direction pH | Firmware | select |  |  | 7119 | ja | – | – | both |
| `5.5023` | `cl_dos_config` | Dosierrichtung Chlor (cl dos config) | Dosing Direction Chlorine | Firmware | select |  |  | 7118 | ja | – | – | both |
| `5.5024` | `br_dos_config` | Dosierrichtung Brom (br dos config) | Dosing Direction Br | Firmware | select |  |  | 7118 | ja | – | – | both |
| `5.5025` | `mv_dos_config` | Dosierrichtung mV (Redox) | Dosing Direction mV | Firmware | select |  |  | 7118 | ja | – | – | both |
| `5.5026` | `ph_manual_dos_dir` | Dosierrichtung Hand-Dosierung | Manual Dosing Direction | Firmware | select |  |  | 7119 | ja | – | – | both |
| `5.5027` | `ph_pump_type` | Pumpentyp pH | Pump type pH | Firmware | select |  |  | 7147 | ja | – | – | both |
| `5.5028` | `cl_pump_type` | Pumpentyp Chlor | Pump type Chlorine | Firmware | select |  |  | 7147 | ja | – | – | both |
| `5.5029` | `br_pump_type` | Pumpentyp Brom | Pump type Bromine | Firmware | select |  |  | 7147 | ja | – | – | both |
| `5.5030` | `mv_pump_type` | Pumpentyp Redox (Chlor) | Pump type Redox (Chlorine) | Firmware | select |  |  | 7147 | ja | – | – | both |
| `5.5031` | `o2_pump_type` | Pumpentyp O2 (BayroSoft) | Pump type O2 (BayroSoft) | Firmware | select |  |  | 7147 | ja | – | – | both |
| `5.5032` | `ph_hose_cfg` | Pumpenkonfiguration pH | Pump config. pH | Firmware | select |  |  | 7152 | ja | – | – | both |
| `5.5033` | `cl_hose_cfg` | Pumpenkonfiguration Chlor | Pump config. chlorine | Firmware | select |  |  | 7152 | ja | – | – | both |
| `5.5034` | `br_hose_cfg` | Dosierleistung Brom (br hose cfg) | Dosing rate Bromine | Firmware | select |  |  | 7152 | ja | – | – | both |
| `5.5035` | `mv_hose_cfg` | Pumpenkonfiguration Redox (Chlor) | Pump config. Redox (Chlorine) | Firmware | select |  |  | 7152 | ja | – | – | both |
| `5.5036` | `o2_hose_cfg` | Pumpenkonfiguration O2 (BayroSoft) | Pump config. O2 (BayroSoft) | Firmware | select |  |  | 7152 | ja | – | – | both |
| `5.5037` | `t1_sensor` | Temperatur-Sensor T1 [3] (-20°C-50°C) | Temperature Sensor T1 [3] (-20°C-50°C) | Firmware | select |  |  | 7157 | ja | – | – | both |
| `5.5038` | `t2_sensor` | Temperatur-Sensor T2 [4] (-20°C-50°C) | Temperature Sensor T2 [4] (-20°C-50°C) | Firmware | select |  |  | 7157 | ja | – | – | both |
| `5.5039` | `t3_sensor` | Temperatur-Sensor T3 [5] (-20°C-99°C) | Temperature Sensor T3 [5] (-20°C-99°C) | Firmware | select |  |  | 7157 | ja | – | – | both |
| `5.5040` | `cl_br` | Pflegemethode Desinfektion | Care method disinfection | Firmware | select |  |  | 7141 | ja | – | – | both |
| `5.5041` | `o2_t_comp` | O2 Temperatur-Kompensation | O2 temperature compensation | Firmware | select |  |  | 7020 | ja | ja | ja | both |
| `5.5042` | `o2_6s_dos` | 6s-Dosierung | 6s Dosing | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5043` | `o2_dos_day` | Haupt-Dosiertag O2 (BayroSoft) | Dosing Day O2 (BayroSoft) | Firmware | select |  |  | 7026 | ja | – | – | both |
| `5.5044` | `o2_addon_days` | Wochentage | Days of Week | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5045` | `o2_manual_dos_config` | Hand-Dosiermenge | Manual Dosing Amount | Firmware | select |  |  | 7160 | ja | – | – | both |
| `5.5046` | `out1_day_of_week_1` | Ausgang 1 Zeitschaltuhr 1: Wochentage | Output 1 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5047` | `out1_day_of_week_2` | Ausgang 1 Zeitschaltuhr 2: Wochentage | Output 1 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5048` | `out1_day_of_week_3` | Ausgang 1 Zeitschaltuhr 3: Wochentage | Output 1 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5049` | `out2_day_of_week_1` | Ausgang 2 Zeitschaltuhr 1: Wochentage | Output 2 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5050` | `out2_day_of_week_2` | Ausgang 2 Zeitschaltuhr 2: Wochentage | Output 2 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5051` | `out2_day_of_week_3` | Ausgang 2 Zeitschaltuhr 3: Wochentage | Output 2 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5052` | `out1_mode` | Betriebsart (Ausgang 1) [5.5052] | Mode of Operation (Output 1) [5.5052] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5053` | `out2_mode` | Betriebsart (Ausgang 2) [5.5053] | Mode of Operation (Output 2) [5.5053] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5054` | `out1_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 1) | Blocked if missing flow (Output 1) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5055` | `out2_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 2) | Blocked if missing flow (Output 2) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5056` | `graph_mode_ph` | Skalierung pH | Scaling pH | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5057` | `graph_mode_cl` | Skalierung Chlor | Scaling Chlorine | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5058` | `graph_mode_mv` | Skalierung Redox (mV) | Scaling Redox (mV) | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5059` | `graph_mode_t` | Skalierung Temperatur T | Scaling Temperatur T | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5060` | `graph_mode_o2` | Skalierung O2 (BayroSoft) | Scaling O2 (BayroSoft) | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5061` | `user_1` | Benutzer (lokal) | User (local) | Firmware | select |  |  | 7101 | ja | – | – | both |
| `5.5062` | `user_2` | Benutzer (Fernzugriff Session 1) | User (remote session 1) | Firmware | select |  |  | 7101 | ja | – | – | both |
| `5.5063` | `user_3` | Benutzer (Fernzugriff Session 2) | User (remote session 2) | Firmware | select |  |  | 7101 | ja | – | – | both |
| `5.5064` | `user_4` | Benutzer (Fernzugriff Session 3) | User (remote session 3) | Firmware | select |  |  | 7101 | ja | – | – | both |
| `5.5065` | `user_5` | Benutzer (Fernzugriff Session 4) | User (remote session 4) | Firmware | select |  |  | 7101 | ja | – | – | both |
| `5.5066` | `customer_code_on_off` | Kunden Code | Customer Code | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5067` | `service_code_on_off` | Service Code | Service Code | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5068` | `summer_time` | Sommer-/Winterzeit | Summer / winter time | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5069` | `type_new` | Neue Pflegemethode | New care method | Firmware | select |  |  | 7131 | ja | – | – | both |
| `5.5070` | `controller_type` | Geräte-Typ | Device Type | Firmware | select |  |  | 7368 | ja | – | – | both |
| `5.5071` | `pc_phone_no_1_on` | Telefon-Nr. 1 | Phone Number 1 | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5072` | `pc_phone_no_2_on` | Telefon-Nr. 2 | Phone Number 2 | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5073` | `pc_pin_on` | SMS-PIN | SMS-PIN | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5074` | `pc_flow_sms` | Flow-Alarm-SMS | Flow Alarm SMS | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5075` | `current_range` | Strom-Bereich Messwert-Ausgabe | Current Range measured value output | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5076` | `current_cl` | Mess-Bereich Chlor | Chlorine Measurement Range | Firmware | select |  |  | 7146 | ja | – | – | both |
| `5.5077` | `current_br` | Mess-Bereich Brom | Bromine Range | Firmware | select |  |  | 7146 | ja | – | – | both |
| `5.5078` | `language` | Menü-Sprache | Menu Language | Firmware | select |  |  | 7033 | ja | – | – | both |
| `5.5079` | `default_set` | Default-Satz | Default Set | Firmware | select |  |  | 7066 | ja | – | – | both |
| `5.5080` | `default_activate` | Default aktivieren | Activate Defaults | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5081` | `commissioning_mode` | Erstinbetriebnahme | Commissioning | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5082` | `powerdown_on_off` | Energiespar-Modus (powerdown on off) | Powerdown Mode | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5083` | `demo_graph` | Grafik-Demo | Graph Demo | Firmware | switch |  |  | 7002 | ja | – | – | both |
| `5.5084` | `demo_var` | Messwert-Demo | Measurement demo | Firmware | switch |  |  | 7002 | ja | – | – | both |
| `5.5085` | `demo_alarm` | Alarm-Demo | Alarm demo | Firmware | switch |  |  | 7002 | ja | – | – | both |
| `5.5086` | `tester_name` | Prüfer | Tester | Firmware | select |  |  | 7165 | ja | – | – | both |
| `5.5087` | `dhcp` | IP-Adresse automatisch beziehen | Obtain IP address automatically | Firmware | select |  |  | 7171 | ja | – | – | both |
| `5.5088` | `background` | Hintergrund-Bild | Background image | Firmware | select |  |  | 7182 | ja | – | – | both |
| `5.5089` | `show_all` | Alle Ereignisse anzeigen | Display all events | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5090` | `show_flow` | Flow-Alarme anzeigen | Display flow alarms | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5091` | `show_alarms` | Sonstige Alarme anzeigen | Display other alarms | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5092` | `show_cal` | Kalibrierungen anzeigen | Display calibrations | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5093` | `show_param` | Parameter-Änderungen anzeigen | Display parameter changes | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5094` | `dos_mode_ph` | Dosier-Modus pH | Dosing mode pH | Firmware | select |  |  | 7184 | ja | – | – | both |
| `5.5095` | `dos_mode_ph_cycle` | Dosier-Modus pH (Dosier-Zyklus) | Dosing mode pH (dosing cycle) | Firmware | select |  |  | 7187 | ja | – | – | both |
| `5.5096` | `dos_mode_ph_pulses` | Dosier-Modus pH (Dosier-Impulse) | Dosing mode pH (dosing pulses) | Firmware | select |  |  | 7187 | ja | – | – | both |
| `5.5097` | `dos_mode_ph_activation` | Aktivierung (dos mode ph activation) | Activation (dos mode ph activation) | Firmware | select |  |  | 7189 | ja | – | – | both |
| `5.5098` | `dos_mode_cl` | Dosier-Modus Cl | Dosing mode Chlorine | Firmware | select |  |  | 7184 | ja | – | – | both |
| `5.5099` | `dos_mode_cl_cycle` | Dosier-Modus Cl (Dosier-Zyklus) | Dosing mode Chlorine (dosing cycle) | Firmware | select |  |  | 7187 | ja | – | – | both |
| `5.5100` | `dos_mode_cl_pulses` | Dosier-Modus Cl (Dosier-Impulse) | Dosing mode Chlorine (dosing pulses) | Firmware | select |  |  | 7187 | ja | – | – | both |
| `5.5101` | `dos_mode_cl_activation` | Aktivierung (dos mode cl activation) | Activation (dos mode cl activation) | Firmware | select |  |  | 7189 | ja | – | – | both |
| `5.5102` | `style` | Menü Style | Menu Style | Firmware | select |  |  | 7193 | ja | – | – | both |
| `5.5103` | `graph_scale` | Zeitbereich Messwertgrafik | Measurement Graph Time Range | Firmware | select |  |  | 7200 | ja | – | – | both |
| `5.5104` | `icon_set` | Icon Style | Icon Style | Firmware | select |  |  | 7194 | ja | – | – | both |
| `5.5105` | `graph_email_recipients` | Messwertgrafik e-mail Empfänger | Measurement graph email recipients | Firmware | sensor |  |  | 7197 | ja | – | – | both |
| `5.5106` | `email_address_1_active` | e-mail Empfänger 1 (email address 1 active) | Email recipient 1 | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5107` | `email_address_2_active` | e-mail Empfänger 2 (email address 2 active) | Email recipient 2 | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5108` | `email_address_3_active` | e-mail Empfänger 3 (email address 3 active) | Email recipient 3 | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5109` | `user_level_1` | Benutzer-Level (Menü-Zugriff) (user level 1) | User level (menu access) (user level 1) | Firmware | select |  |  | 7206 | ja | – | – | both |
| `5.5110` | `user_level_2` | Benutzer-Level (Menü-Zugriff) (user level 2) | User level (menu access) (user level 2) | Firmware | select |  |  | 7206 | ja | – | – | both |
| `5.5111` | `user_level_3` | Benutzer-Level (Menü-Zugriff) (user level 3) | User level (menu access) (user level 3) | Firmware | select |  |  | 7206 | ja | – | – | both |
| `5.5112` | `user_level_4` | Benutzer-Level (Menü-Zugriff) (user level 4) | User level (menu access) (user level 4) | Firmware | select |  |  | 7206 | ja | – | – | both |
| `5.5113` | `graph_store_active` | Automatische Speicherung | Automatic storage | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5114` | `select_image_on_usb` | Neues Bild vom USB-Stick | New Image from USB stick | Firmware | select |  |  | 7415 | ja | – | – | both |
| `5.5115` | `select_config_on_usb` | Auswahl der Konfiguration | Select Configuration | Firmware | select |  |  | 7212 | ja | – | – | both |
| `5.5116` | `graph_store_period` | Automatischer Speicher-Zyklus | Automatic storage cycle | Firmware | select |  |  | 7203 | ja | – | – | both |
| `5.5117` | `user_image_to_be_replaced` | Zu ersetzendes Hintergrundbild | Background image to be replaced | Firmware | select |  |  | 7213 | ja | – | – | both |
| `5.5118` | `out3_day_of_week_1` | Ausgang 3 Zeitschaltuhr 1: Wochentage | Output 3 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5119` | `out3_day_of_week_2` | Ausgang 3 Zeitschaltuhr 2: Wochentage | Output 3 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5120` | `out3_day_of_week_3` | Ausgang 3 Zeitschaltuhr 3: Wochentage | Output 3 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5121` | `out4_day_of_week_1` | Ausgang 4 Zeitschaltuhr 1: Wochentage | Output 4 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5122` | `out4_day_of_week_2` | Ausgang 4 Zeitschaltuhr 2: Wochentage | Output 4 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5123` | `out4_day_of_week_3` | Ausgang 4 Zeitschaltuhr 3: Wochentage | Output 4 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5124` | `out3_mode` | Betriebsart (Ausgang 3) [5.5124] | Mode of Operation (Output 3) [5.5124] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5125` | `out4_mode` | Betriebsart (Ausgang 4) [5.5125] | Mode of Operation (Output 4) [5.5125] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5126` | `out3_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 3) | Blocked if missing flow (Output 3) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5127` | `out4_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 4) | Blocked if missing flow (Output 4) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5128` | `out1_on_off_x` | Out 1 (Ausgang 1) [5.5128] | Out 1 (Output 1) [5.5128] | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5129` | `out2_on_off_x` | Out 2 (Ausgang 2) [5.5129] | Out 2 (Output 2) [5.5129] | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5130` | `out3_on_off_x` | Out 3 (Ausgang 3) [5.5130] | Out 3 (Output 3) [5.5130] | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5131` | `out4_on_off_x` | Out 4 (Ausgang 4) [5.5131] | Out 4 (Output 4) [5.5131] | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5132` | `ph_on_off_x` | pH (ph on off x) | pH (ph on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5133` | `cl_on_off_x` | Cl (cl on off x) | Chlorine | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5134` | `br_on_off_x` | Br (br on off x) | Bromine | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5135` | `mv_on_off_x` | mV (mv on off x) | mV (mv on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5136` | `o2_on_off_x` | O2 (o2 on off x) | O2 (o2 on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5137` | `out1_active` | Verwende (Ausgang 1) | Use (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5138` | `out1_output` | Relais-Ausgang (1) | Relay output (1) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5139` | `out1_p1_input` | Verwendeter Schalt-Eingang (Ausgang 1) [5.5139] | Used switch input (Output 1) [5.5139] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5140` | `out1_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 1) | Type of external switch (Output 1) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5141` | `out1_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 1) [5.5141] | External switch on (Output 1) [5.5141] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5142` | `out1_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 1) [5.5142] | External switch off (Output 1) [5.5142] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5143` | `out1_p1_button` | Funktion des externen Tasters (Ausgang 1) [5.5143] | External push button function (Output 1) [5.5143] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5144` | `out2_active` | Verwende (Ausgang 2) | Use (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5145` | `out2_output` | Relais-Ausgang (2) | Relay output (2) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5146` | `out2_p1_input` | Verwendeter Schalt-Eingang (Ausgang 2) [5.5146] | Used switch input (Output 2) [5.5146] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5147` | `out2_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 2) | Type of external switch (Output 2) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5148` | `out2_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 2) [5.5148] | External switch on (Output 2) [5.5148] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5149` | `out2_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 2) [5.5149] | External switch off (Output 2) [5.5149] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5150` | `out2_p1_button` | Funktion des externen Tasters (Ausgang 2) [5.5150] | External push button function (Output 2) [5.5150] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5151` | `out3_active` | Verwende (Ausgang 3) | Use (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5152` | `out3_output` | Relais-Ausgang (3) | Relay output (3) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5153` | `out3_p1_input` | Verwendeter Schalt-Eingang (Ausgang 3) [5.5153] | Used switch input (Output 3) [5.5153] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5154` | `out3_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 3) | Type of external switch (Output 3) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5155` | `out3_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 3) [5.5155] | External switch on (Output 3) [5.5155] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5156` | `out3_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 3) [5.5156] | External switch off (Output 3) [5.5156] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5157` | `out3_p1_button` | Funktion des externen Tasters (Ausgang 3) [5.5157] | External push button function (Output 3) [5.5157] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5158` | `out4_active` | Verwende (Ausgang 4) | Use (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5159` | `out4_output` | Relais-Ausgang (4) | Relay output (4) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5160` | `out4_p1_input` | Verwendeter Schalt-Eingang (Ausgang 4) [5.5160] | Used switch input (Output 4) [5.5160] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5161` | `out4_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 4) | Type of external switch (Output 4) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5162` | `out4_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 4) [5.5162] | External switch on (Output 4) [5.5162] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5163` | `out4_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 4) [5.5163] | External switch off (Output 4) [5.5163] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5164` | `out4_p1_button` | Funktion des externen Tasters (Ausgang 4) [5.5164] | External push button function (Output 4) [5.5164] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5165` | `flock_active` | Verwende Flockmatic-Pumpe | Use Flockmatic pump | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5166` | `flock_mode` | Betriebsart Flockmatic (flock mode) | Flockmatic Mode of Operation (flock mode) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5167` | `flock_on_off_x` | Flockmatic (flock on off x) | Flockmatic (flock on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5168` | `flock_output` | Relais-Ausgang Flockmatic | Flockmatic relay output | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5169` | `flock_flow_blocking` | Blockierung bei fehlendem Durchfluss (flock flow blocking) | Blocked if missing flow (flock flow blocking) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5170` | `pump_active` | Filterpumpen-Steuerung verwenden | Use filter pump control | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5171` | `pump_mode` | Betriebsart Filterpumpe (pump mode) | Filter pump Mode of Operation (pump mode) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5172` | `pump_on_off_x` | Filterpumpe (pump on off x) | Filter pump | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5173` | `pump_output_normal` | Relais-Ausgang 'Normal-Betrieb' (pump output normal) | Relay output 'Normal mode' (pump output normal) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5174` | `pump_output_eco` | Relais-Ausgang 'Eco-Betrieb' (pump output eco) | Relay output 'Eco mode' (pump output eco) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5175` | `pump_output_high` | Relais-Ausgang 'Erhöhte Leistung' | Relay output 'Increased mode' | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5176` | `pump_output_on` | Relais-Ausgang 'Filterpumpe ein/aus' | Relay output 'Filter pump on/off' | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5177` | `pump_switch1_input` | Externer Schalter 1 (Filterpumpe) | External switch 1 (Filter pump) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5178` | `pump_switch1_type` | Typ des externen Schalters / Tasters 1 | Type of switching program 1 | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5179` | `pump_switch1_on` | Externer Schalter 1 ein | External switch 1 on | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5180` | `pump_switch1_off` | Externer Schalter 1 aus | External switch 1 off | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5181` | `pump_button1` | Funktion des externen Tasters 1 | External push button 1 function | Firmware | select |  |  | 7296 | ja | – | – | both |
| `5.5182` | `pump_control` | Ansteuerung der Filter-Pumpe | Filter pump control interface | Firmware | select |  |  | 7243 | ja | – | – | both |
| `5.5183` | `pump_current_out` | Stromausgang Filterpumpe | Used current output filter pump | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5184` | `pump_mode_1` | Filterpumpe Zeitschaltuhr 1: Betriebsart | Filter pump timer 1: mode | Firmware | select |  |  | 7240 | ja | ja | ja | both |
| `5.5185` | `pump_mode_2` | Filterpumpe Zeitschaltuhr 2: Betriebsart | Filter pump timer 2: mode | Firmware | select |  |  | 7240 | ja | ja | ja | both |
| `5.5186` | `pump_mode_3` | Filterpumpe Zeitschaltuhr 3: Betriebsart | Filter pump timer 3: mode | Firmware | select |  |  | 7240 | ja | ja | ja | both |
| `5.5187` | `pump_mode_4` | Filterpumpe Zeitschaltuhr 4: Betriebsart | Filter pump timer 4: mode | Firmware | select |  |  | 7240 | ja | ja | ja | both |
| `5.5188` | `pump_mode_5` | Filterpumpe Zeitschaltuhr 5: Betriebsart | Filter pump timer 5: mode | Firmware | select |  |  | 7240 | ja | ja | ja | both |
| `5.5189` | `pump_mode_6` | Filterpumpe Zeitschaltuhr 6: Betriebsart | Filter pump timer 6: mode | Firmware | select |  |  | 7240 | ja | ja | ja | both |
| `5.5190` | `eco_active` | Eco-Betrieb (eco active) | Eco mode (eco active) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5191` | `eco_mode` | Betriebsart Eco-Betrieb (eco mode) | Eco Mode Mode of Operation | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5192` | `eco_on_off_x` | Eco-Betrieb (eco on off x) | Eco mode (eco on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5193` | `eco_output_normal` | Relais-Ausgang 'Normal-Betrieb' (eco output normal) | Relay output 'Normal mode' (eco output normal) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5194` | `eco_output_eco` | Relais-Ausgang 'Eco-Betrieb' (eco output eco) | Relay output 'Eco mode' (eco output eco) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5195` | `eco_switch_input` | Externer Schalter (Eco-Betrieb) | External switch (Eco mode) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5196` | `eco_switch_type` | Typ des externen Schalters / Tasters (eco switch type) | Type of external switch (eco switch type) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5197` | `eco_switch_on` | Externer Schalter ein (eco switch on) | External switch on (eco switch on) | Firmware | select |  |  | 7316 | ja | – | – | both |
| `5.5198` | `eco_switch_off` | Externer Schalter aus (eco switch off) | External switch off (eco switch off) | Firmware | select |  |  | 7318 | ja | – | – | both |
| `5.5199` | `eco_button` | Funktion des externen Tasters (eco button) | External push button function (eco button) | Firmware | select |  |  | 7319 | ja | – | – | both |
| `5.5200` | `flock_day_of_week_1` | Wochentage (1) (flock day of week 1) | Days of the Week (1) (flock day of week 1) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5201` | `flock_day_of_week_2` | Wochentage (2) (flock day of week 2) | Days of Week (2) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5202` | `flock_day_of_week_3` | Wochentage (3) (flock day of week 3) | Days of the Week (3) (flock day of week 3) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5203` | `pump_day_of_week_1` | Filterpumpe Zeitschaltuhr 1: Wochentage | Filter pump timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5204` | `pump_day_of_week_2` | Filterpumpe Zeitschaltuhr 2: Wochentage | Filter pump timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5205` | `pump_day_of_week_3` | Filterpumpe Zeitschaltuhr 3: Wochentage | Filter pump timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5206` | `pump_day_of_week_4` | Filterpumpe Zeitschaltuhr 4: Wochentage | Filter pump timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5207` | `pump_day_of_week_5` | Filterpumpe Zeitschaltuhr 5: Wochentage | Filter pump timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5208` | `pump_day_of_week_6` | Filterpumpe Zeitschaltuhr 6: Wochentage | Filter pump timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5209` | `eco_day_of_week_1` | Wochentage (1) (eco day of week 1) | Days of the Week (1) (eco day of week 1) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5210` | `eco_day_of_week_2` | Wochentage (2) (eco day of week 2) | Days of the Week (2) (eco day of week 2) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5211` | `eco_day_of_week_3` | Wochentage (3) (eco day of week 3) | Days of the Week (3) (eco day of week 3) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5212` | `heating_active` | Beckenheizung | Use Heating | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5213` | `heating_mode` | Betriebsart Beckenheizung | Heating Mode of Operation | Firmware | select |  |  | 7006 | ja | ja | ja | both |
| `5.5214` | `heating_on_off_x` | Heizung (heating on off x) | Heating (heating on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5215` | `heating_t_input` | Heizung: Temperatur-Eingang Becken | Heating: pool temperature input | Firmware | select |  |  | 7260 | ja | ja | ja | both |
| `5.5216` | `heating_on_output` | Relais-Ausgang 'Heizen' (heating on output) | Relay output 'Heating' | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5217` | `heating_off_output` | Relais-Ausgang 'Nicht heizen' (heating off output) | Relay output 'No heating' (heating off output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5218` | `heating_switch_input` | Externer Schalter (Heizung) | External switch (Heating) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5219` | `heating_switch_type` | Typ des externen Schalters / Tasters (heating switch type) | Type of external switch (heating switch type) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5220` | `heating_switch_on` | Externer Schalter ein (heating switch on) | External switch on (heating switch on) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5221` | `heating_switch_off` | Externer Schalter aus (heating switch off) | External switch off (heating switch off) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5222` | `heating_button` | Funktion des externen Tasters (heating button) | External push button function (heating button) | Firmware | select |  |  | 7236 | ja | – | – | both |
| `5.5223` | `solar_active` | Solarheizung | Solar Heating | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5224` | `solar_mode` | Betriebsart Solarheizung | Solar Heating Mode of Operation | Firmware | select |  |  | 7006 | ja | ja | ja | both |
| `5.5225` | `solar_on_off_x` | Solar (solar on off x) | Solar (solar on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5226` | `solar_t_input` | Temperatur-Eingang Becken (solar t input) | Pool temperature input (solar t input) | Firmware | select |  |  | 7260 | ja | – | – | both |
| `5.5227` | `solar_t_solar_input` | Temperatur-Eingang Solar | Solar temperature input | Firmware | select |  |  | 7261 | ja | – | – | both |
| `5.5228` | `solar_on_output` | Relais-Ausgang 'Heizen' (solar on output) | Relay output 'heating' | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5229` | `solar_off_output` | Relais-Ausgang 'Nicht heizen' (solar off output) | Relay output 'No heating' (solar off output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5230` | `solar_switch_input` | Externer Schalter (Solar) | External switch (Solar) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5231` | `solar_switch_type` | Typ des externen Schalters / Tasters (solar switch type) | Type of external switch (solar switch type) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5232` | `solar_switch_on` | Externer Schalter ein (solar switch on) | External switch on (solar switch on) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5233` | `solar_switch_off` | Externer Schalter aus (solar switch off) | External switch off (solar switch off) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5234` | `solar_button` | Funktion des externen Tasters (solar button) | External push button function (solar button) | Firmware | select |  |  | 7236 | ja | – | – | both |
| `5.5235` | `solar_cooling_active` | Kühlung des Beckenwassers | Cooling function | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5236` | `master_mode` | Allgemeine Freigabe (alle Ausgänge) | General Enable (all outputs) | Firmware | select |  |  | 7252 | ja | – | – | both |
| `5.5237` | `master_on_off_x` | Master on/off (master on off x) | Master on/off (master on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5238` | `salt_active` | Salz-Elektrolyse (salt active) | Salt electrolysis (salt active) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5239` | `salt_mode` | Betriebsart Salz-Elektrolyse (salt mode) | Salt electrolysis Mode of Operation | Firmware | select |  |  | 7266 | ja | – | – | both |
| `5.5240` | `salt_on_off_x` | Salz-Elektrolyse (salt on off x) | Salt electrolysis (salt on off x) | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5241` | `salt_current_out` | Stromausgang Salzelektrolyse | Used current output salt electrolysis | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5242` | `feature_box_1` | CAN Feature-Box 1 | CAN Feature box 1 | Firmware | select |  |  | 7265 | ja | – | – | both |
| `5.5243` | `feature_box_2` | CAN Feature-Box 2 | CAN Feature box 2 | Firmware | select |  |  | 7265 | ja | – | – | both |
| `5.5244` | `feature_box_3` | CAN Feature-Box 3 | CAN Feature box 3 | Firmware | select |  |  | 7265 | ja | – | – | both |
| `5.5245` | `feature_box_4` | CAN Feature-Box 4 | CAN Feature box 4 | Firmware | select |  |  | 7265 | ja | – | – | both |
| `5.5246` | `simulate_values` | Messwert-Simulation | Simulate measurement | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5247` | `user_level_5` | Benutzer-Level (Menü-Zugriff) (user level 5) | User level (menu access) (user level 5) | Firmware | select |  |  | 7206 | ja | – | – | both |
| `5.5248` | `remote_user_1_level` | Benutzer-Level (Fernzugriff) (remote user 1 level) | User level (remote access) (remote user 1 level) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5249` | `remote_user_2_level` | Benutzer-Level (Fernzugriff) (remote user 2 level) | User level (remote access) (remote user 2 level) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5250` | `remote_user_3_level` | Benutzer-Level (Fernzugriff) (remote user 3 level) | User level (remote access) (remote user 3 level) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5251` | `remote_user_4_level` | Benutzer-Level (Fernzugriff) (remote user 4 level) | User level (remote access) (remote user 4 level) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5252` | `out1_1_interval` | Intervall-Betrieb (1) (Ausgang 1) | Interval mode (1) (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5253` | `out1_2_interval` | Intervall-Betrieb (2) (Ausgang 1) | Interval mode (2) (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5254` | `out1_3_interval` | Intervall-Betrieb (3) (Ausgang 1) | Interval mode (3) (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5255` | `out2_1_interval` | Intervall-Betrieb (1) (Ausgang 2) | Interval mode (1) (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5256` | `out2_2_interval` | Intervall-Betrieb (2) (Ausgang 2) | Interval mode (2) (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5257` | `out2_3_interval` | Intervall-Betrieb (3) (Ausgang 2) | Interval mode (3) (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5258` | `out3_1_interval` | Intervall-Betrieb (1) (Ausgang 3) | Interval mode (1) (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5259` | `out3_2_interval` | Intervall-Betrieb (2) (Ausgang 3) | Interval mode (2) (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5260` | `out3_3_interval` | Intervall-Betrieb (3) (Ausgang 3) | Interval mode (3) (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5261` | `out4_1_interval` | Intervall-Betrieb (1) (Ausgang 4) | Interval mode (1) (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5262` | `out4_2_interval` | Intervall-Betrieb (2) (Ausgang 4) | Interval mode (2) (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5263` | `out4_3_interval` | Intervall-Betrieb (3) (Ausgang 4) | Interval mode (3) (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5264` | `mode_menu_user_level` | Benutzer-Level für Mode-Menü | User level for Mode menu | Firmware | select |  |  | 7206 | ja | – | – | both |
| `5.5265` | `cal_user_level` | Benutzer-Level für 1-Punkt-Kalibrierung | User level for 1-point-calibration | Firmware | select |  |  | 7207 | ja | – | – | both |
| `5.5266` | `man_dos_user_level` | Benutzer-Level für Hand-Dosierung | User level for manual dosing | Firmware | select |  |  | 7207 | ja | – | – | both |
| `5.5267` | `out1_remote` | Fernzugriff (Ausgang 1) | Remote access (Output 1) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5268` | `out2_remote` | Fernzugriff (Ausgang 2) | Remote access (Output 2) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5269` | `out3_remote` | Fernzugriff (Ausgang 3) | Remote access (Output 3) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5270` | `out4_remote` | Fernzugriff (Ausgang 4) | Remote access (Output 4) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5271` | `out1_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 1) | Show Quick Buttons in Mode menu (Output 1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5272` | `out2_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 2) | Show Quick Buttons in Mode menu (Output 2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5273` | `out3_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 3) | Show Quick Buttons in Mode menu (Output 3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5274` | `out4_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 4) | Show Quick Buttons in Mode menu (Output 4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5275` | `cal_remote` | Fernzugriff Kalibrierung | Remote access for calibration | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5276` | `man_dos_remote` | Fernzugriff Hand-Dosierung | Remote access for manual dosing | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5277` | `remote_user_5_level` | Benutzer-Level (Fernzugriff) (remote user 5 level) | User level (remote access) (remote user 5 level) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5278` | `remote_user_6_level` | Benutzer-Level 6 (Fernzugriff) | User level 6 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5279` | `remote_user_7_level` | Benutzer-Level 7 (Fernzugriff) | User level 7 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5280` | `remote_user_8_level` | Benutzer-Level 8 (Fernzugriff) | User level 8 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5281` | `remote_user_9_level` | Benutzer-Level 9 (Fernzugriff) | User level 9 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5282` | `remote_user_10_level` | Benutzer-Level 10 (Fernzugriff) | User level 10 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5283` | `remote_user_11_level` | Benutzer-Level 11 (Fernzugriff) | User level 11 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5284` | `remote_user_12_level` | Benutzer-Level 12 (Fernzugriff) | User level 12 (remote access) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5285` | `mode_menu_remote` | Fernzugriff Mode-Menü | Remote access to Mode menu | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5286` | `remote_user1_enabled` | Fernzugriff Benutzer 1 freigeben | Enable remote access User 1 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5287` | `remote_user2_enabled` | Fernzugriff Benutzer 2 freigeben | Enable remote access User 2 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5288` | `remote_user3_enabled` | Fernzugriff Benutzer 3 freigeben | Enable remote access User 3 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5289` | `remote_user4_enabled` | Fernzugriff Benutzer 4 freigeben | Enable remote access User 4 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5290` | `remote_user5_enabled` | Fernzugriff Benutzer 5 freigeben | Enable remote access User 5 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5291` | `flow_input` | Eingang für Durchfluss-Überwachung | Flow monitoring input(s) | Firmware | select |  |  | 7270 | ja | – | – | both |
| `5.5292` | `ph_plus_level_input` | Optionaler Niveau-Eingang für pH-Plus | Optional level input for pH-Plus | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5293` | `event_filter` | Angezeigte Event-Kategorien | Displayed event categories | Firmware | sensor |  |  | 7273 | ja | – | – | both |
| `5.5294` | `t1_function` | Funktion Temp.-Sensor T1 [3] | Temp. sensor T1 [3] function | Firmware | select |  |  | 7283 | ja | ja | ja | both |
| `5.5295` | `t2_function` | Funktion Temp.-Sensor T2 [4] | Temp. sensor T2 [4] function | Firmware | select |  |  | 7006 | ja | ja | ja | both |
| `5.5296` | `t3_function` | Funktion Temp.-Sensor T3 [5] | Temp. sensor T3 [5] function | Firmware | select |  |  | 7006 | ja | ja | ja | both |
| `5.5297` | `code_active` | Menü-Login | Menu login | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5298` | `allow_ip_config` | IP-Konfiguration erlauben | Allow for IP configuration | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5299` | `current_out_ph` | Stromausgang pH (current out ph) | Current output pH | Firmware | select |  |  | 7245 | ja | – | – | both |
| `5.5300` | `current_out_mv` | Stromausgang Redox (mV) | Current output Redox (mV) | Firmware | select |  |  | 7247 | ja | – | – | both |
| `5.5301` | `current_out_cl` | Stromausgang Chlor | Current output Chlorine | Firmware | select |  |  | 7246 | ja | – | – | both |
| `5.5302` | `current_out_br` | Stromausgang Brom | Current output Bromine | Firmware | select |  |  | 7246 | ja | – | – | both |
| `5.5303` | `current_out_t1` | Stromausgang Temperatur T1 | Current output temperature T1 | Firmware | select |  |  | 7248 | ja | – | – | both |
| `5.5304` | `current_out_t2` | Stromausgang Temperatur T2 | Current output temperature T2 | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5305` | `current_out_t3` | Stromausgang Temperatur T3 | Current output temperature T3 | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5306` | `current_out_o2` | Stromausgang O2 (BayroSoft) | Current output O2 (BayroSoft) | Firmware | select |  |  | 7247 | ja | – | – | both |
| `5.5307` | `current_range_ph` | Strombereich pH | Current range pH | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5308` | `current_range_mv` | Strombereich Redox (mV) | Current range mV (redox) | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5309` | `current_range_cl` | Strombereich Chlor | Current range Chlorine | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5310` | `current_range_br` | Strombereich Brom | Current range Bromine | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5311` | `current_range_t1` | Strombereich Temperatur T1 | Current range temperature T1 | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5312` | `current_range_t2` | Strombereich Temperatur T2 | Current range temperature T2 | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5313` | `current_range_t3` | Strombereich Temperatur T3 | Current range temperature T3 | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5314` | `current_range_o2` | Strombereich O2 (BayroSoft) | Current range O2 (BayroSoft) | Firmware | select |  |  | 7144 | ja | – | – | both |
| `5.5315` | `out1_blocking_input` | Blockierung durch Eingang (Ausgang 1) | Blocking by input (Output 1) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5316` | `out1_blocking_output` | Blockierung durch Ausgang (Ausgang 1) | Blocking by output (Output 1) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5317` | `out1_blocking_input_state` | Blockierung wenn… (Ausgang 1) [5.5317] | Blocked if… (Output 1) [5.5317] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5318` | `out1_blocking_output_state` | Blockierung wenn… (Ausgang 1) [5.5318] | Blocked if… (Output 1) [5.5318] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5319` | `out1_day_of_week_4` | Ausgang 1 Zeitschaltuhr 4: Wochentage | Output 1 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5320` | `out1_day_of_week_5` | Ausgang 1 Zeitschaltuhr 5: Wochentage | Output 1 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5321` | `out1_day_of_week_6` | Ausgang 1 Zeitschaltuhr 6: Wochentage | Output 1 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5322` | `out1_4_interval` | Intervall-Betrieb (4) (Ausgang 1) | Interval mode (4) (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5323` | `out1_5_interval` | Intervall-Betrieb (5) (Ausgang 1) | Interval mode (5) (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5324` | `out1_6_interval` | Intervall-Betrieb (6) (Ausgang 1) | Interval mode (6) (Output 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5325` | `out1_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 1) | Blocked in Eco mode (Output 1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5326` | `out1_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 1) | Blocked in Normal mode (Output 1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5327` | `out1_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 1) | Blocked in Increased mode (Output 1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5328` | `out2_blocking_input` | Blockierung durch Eingang (Ausgang 2) | Blocking by input (Output 2) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5329` | `out2_blocking_output` | Blockierung durch Ausgang (Ausgang 2) | Blocking by output (Output 2) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5330` | `out2_blocking_input_state` | Blockierung wenn… (Ausgang 2) [5.5330] | Blocked if… (Output 2) [5.5330] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5331` | `out2_blocking_output_state` | Blockierung wenn… (Ausgang 2) [5.5331] | Blocked if… (Output 2) [5.5331] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5332` | `out2_day_of_week_4` | Ausgang 2 Zeitschaltuhr 4: Wochentage | Output 2 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5333` | `out2_day_of_week_5` | Ausgang 2 Zeitschaltuhr 5: Wochentage | Output 2 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5334` | `out2_day_of_week_6` | Ausgang 2 Zeitschaltuhr 6: Wochentage | Output 2 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5335` | `out2_4_interval` | Intervall-Betrieb (4) (Ausgang 2) | Interval mode (4) (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5336` | `out2_5_interval` | Intervall-Betrieb (5) (Ausgang 2) | Interval mode (5) (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5337` | `out2_6_interval` | Intervall-Betrieb (6) (Ausgang 2) | Interval mode (6) (Output 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5338` | `out2_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 2) | Blocked in Eco mode (Output 2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5339` | `out2_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 2) | Blocked in Normal mode (Output 2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5340` | `out2_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 2) | Blocked in Increased mode (Output 2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5341` | `out3_blocking_input` | Blockierung durch Eingang (Ausgang 3) | Blocking by input (Output 3) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5342` | `out3_blocking_output` | Blockierung durch Ausgang (Ausgang 3) | Blocking by output (Output 3) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5343` | `out3_blocking_input_state` | Blockierung wenn… (Ausgang 3) [5.5343] | Blocked if… (Output 3) [5.5343] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5344` | `out3_blocking_output_state` | Blockierung wenn… (Ausgang 3) [5.5344] | Blocked if… (Output 3) [5.5344] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5345` | `out3_day_of_week_4` | Ausgang 3 Zeitschaltuhr 4: Wochentage | Output 3 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5346` | `out3_day_of_week_5` | Ausgang 3 Zeitschaltuhr 5: Wochentage | Output 3 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5347` | `out3_day_of_week_6` | Ausgang 3 Zeitschaltuhr 6: Wochentage | Output 3 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5348` | `out3_4_interval` | Intervall-Betrieb (4) (Ausgang 3) | Interval mode (4) (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5349` | `out3_5_interval` | Intervall-Betrieb (5) (Ausgang 3) | Interval mode (5) (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5350` | `out3_6_interval` | Intervall-Betrieb (6) (Ausgang 3) | Interval mode (6) (Output 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5351` | `out3_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 3) | Blocked in Eco mode (Output 3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5352` | `out3_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 3) | Blocked in Normal mode (Output 3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5353` | `out3_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 3) | Blocked in Increased mode (Output 3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5354` | `out4_blocking_input` | Blockierung durch Eingang (Ausgang 4) | Blocking by input (Output 4) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5355` | `out4_blocking_output` | Blockierung durch Ausgang (Ausgang 4) | Blocking by output (Output 4) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5356` | `out4_blocking_input_state` | Blockierung wenn… (Ausgang 4) [5.5356] | Blocked if… (Output 4) [5.5356] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5357` | `out4_blocking_output_state` | Blockierung wenn… (Ausgang 4) [5.5357] | Blocked if… (Output 4) [5.5357] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5358` | `out4_day_of_week_4` | Ausgang 4 Zeitschaltuhr 4: Wochentage | Output 4 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5359` | `out4_day_of_week_5` | Ausgang 4 Zeitschaltuhr 5: Wochentage | Output 4 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5360` | `out4_day_of_week_6` | Ausgang 4 Zeitschaltuhr 6: Wochentage | Output 4 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5361` | `out4_4_interval` | Intervall-Betrieb (4) (Ausgang 4) | Interval mode (4) (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5362` | `out4_5_interval` | Intervall-Betrieb (5) (Ausgang 4) | Interval mode (5) (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5363` | `out4_6_interval` | Intervall-Betrieb (6) (Ausgang 4) | Interval mode (6) (Output 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5364` | `out4_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 4) | Blocked in Eco mode (Output 4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5365` | `out4_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 4) | Blocked in Normal mode (Output 4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5366` | `out4_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 4) | Blocked in Increased mode (Output 4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5367` | `pump_remote` | Fernzugriff Filterpumpe | Filter pump remote access | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5368` | `eco_remote` | Fernzugriff Eco-Betrieb | Eco Mode remote access | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5369` | `heating_remote` | Fernzugriff Heizung | Heating remote access | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5370` | `solar_remote` | Fernzugriff Solar | Solar remote access | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5371` | `pump_mode_menu` | Schnell-Schaltflächen im Mode-Menü (pump mode menu) | Show Quick Buttons in Mode menu (pump mode menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5372` | `eco_mode_menu` | Anzeige im Mode-Menü | Show in Mode menu | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5373` | `heating_mode_menu` | Schnell-Schaltflächen im Mode-Menü (heating mode menu) | Show Quick Buttons in Mode menu (heating mode menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5374` | `solar_mode_menu` | Schnell-Schaltflächen im Mode-Menü (solar mode menu) | Show Quick Buttons in Mode menu (solar mode menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5375` | `pump_dosing_eco` | Dosierung bei 'Eco-Betrieb' | Dosing in 'Reduced mode' | Firmware | select |  |  | 7002 | ja | – | – | both |
| `5.5376` | `pump_dosing_high` | Dosierung bei 'Erhöhter Leistung' | Dosing in 'Increased mode' | Firmware | switch |  |  | 7002 | ja | – | – | both |
| `5.5377` | `heating_blocking_input` | Blockierung durch Eingang (heating blocking input) | Blocking by input (heating blocking input) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5378` | `heating_blocking_input_state` | Blockierung wenn… (heating blocking input state) | Blocked if… (heating blocking input state) | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5379` | `solar_blocking_input` | Blockierung durch Eingang (solar blocking input) | Blocking by input (solar blocking input) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5380` | `solar_blocking_input_state` | Blockierung wenn… (solar blocking input state) | Blocked if… (solar blocking input state) | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5381` | `heating_blocked_by_solar` | Blockierung wenn Solar-Heizung aktiv | Blocked if solar heating is active | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5382` | `salt_output` | Relais-Ausgang | Relay output | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5383` | `eco_day_of_week_4` | Wochentage (4) (eco day of week 4) | Days of the Week (4) (eco day of week 4) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5384` | `eco_day_of_week_5` | Wochentage (5) (eco day of week 5) | Days of the Week (5) (eco day of week 5) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5385` | `eco_day_of_week_6` | Wochentage (6) (eco day of week 6) | Days of the Week (6) (eco day of week 6) | Firmware | sensor |  |  | 7546 | ja | – | – | both |
| `5.5386` | `parallel_dosing` | Gleichzeitige Dos. pH & Desinfektion | Simultaneous dosing pH & disinfection | Firmware | select |  |  | 7294 | ja | – | – | both |
| `5.5387` | `pump_switch2_input` | Externer Schalter 2 (Filterpumpe) | External switch 2 (Filter pump) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5388` | `pump_switch2_type` | Typ des externen Schalters / Tasters 2 | Type of switching program 2 | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5389` | `pump_switch2_on` | Externer Schalter 2 ein | External switch 2 on | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5390` | `pump_switch2_off` | Externer Schalter 2 aus | External switch 2 off | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5391` | `pump_button2` | Funktion des externen Tasters 2 | External push button 2 function | Firmware | select |  |  | 7296 | ja | – | – | both |
| `5.5392` | `pump_switch3_input` | Externer Schalter 3 (Filterpumpe) | External switch 3 (Filter pump) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5393` | `pump_switch3_type` | Typ des externen Schalters / Tasters 3 | Type of switching program 3 | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5394` | `pump_switch3_on` | Externer Schalter 3 ein | External switch 3 on | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5395` | `pump_switch3_off` | Externer Schalter 3 aus | External switch 3 off | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5396` | `pump_button3` | Funktion des externen Tasters 3 | External push button 3 function | Firmware | select |  |  | 7296 | ja | – | – | both |
| `5.5397` | `o2_show_test_menu` | O2 Test-Menü anzeigen | Show O2 Test Menu | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5398` | `out1_show_popups` | Sicherheitshinweise anzeigen (Ausgang 1) | Display safety notices (Output 1) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5399` | `out2_show_popups` | Sicherheitshinweise anzeigen (Ausgang 2) | Display safety notices (Output 2) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5400` | `out3_show_popups` | Sicherheitshinweise anzeigen (Ausgang 3) | Display safety notices (Output 3) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5401` | `out4_show_popups` | Sicherheitshinweise anzeigen (Ausgang 4) | Display safety notices (Output 4) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5402` | `mode_menu_show_popup` | Sicherheitshinweis Mode-Menü | Mode menu safety notice | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5403` | `heating_t_antifreeze_input` | Temperatur-Eingang Außentemperatur (heating t antifreeze input) | Ambient temperature input (heating t antifreeze input) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5404` | `solar_t_antifreeze_input` | Temperatur-Eingang Außentemperatur (solar t antifreeze input) | Ambient temperature input (solar t antifreeze input) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5405` | `new_software_version` | Update auf Software-Version | Update to software version | Firmware | select |  |  | 7320 | ja | – | – | both |
| `5.5406` | `sys_config_dest` | Ziel | Destination | Firmware | select |  |  | 7324 | ja | – | – | both |
| `5.5407` | `sys_config_src` | Quelle | Source | Firmware | select |  |  | 7321 | ja | – | – | both |
| `5.5408` | `sys_config_delete` | Zu löschende System-Konfiguration | System configuration to be deleted | Firmware | select |  |  | 7324 | ja | – | – | both |
| `5.5409` | `intelligent_dos_alarm` | Intelligenten Dosier-Alarm verwenden | Use intelligent dosing alarm | Firmware | switch |  |  | 7002 | ja | – | – | both |
| `5.5410` | `email_filter` | Aktive e-mails | Active emails | Firmware | sensor |  |  | 7331 | ja | – | – | both |
| `5.5411` | `t_input_main` | Eingang für Temperatur-Anzeige | Input for temperature display | Firmware | select |  |  | 7260 | ja | – | – | both |
| `5.5412` | `level_ph_plus` | Niveau-Eingang pH-Plus | Level input pH-Plus | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5413` | `level_flockmatic` | Niveau-Eingang Flockmatic | Level input Flockmatic | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5414` | `event_filter_modules` | Angezeigte Funktionen | Displayed functions | Firmware | sensor |  |  | 7335 | ja | – | – | both |
| `5.5415` | `current_out_dos_ph_old` | Stromausgang pH (current out dos ph old) | Used current output pH | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5416` | `current_out_dos_disinf_old` | Stromausgang Desinfektion | Used current output disinfection | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5417` | `graph_mode_br` | Skalierung Brom | Scaling Bromine | Firmware | select |  |  | 7007 | ja | – | – | both |
| `5.5418` | `al_cfg_sound_level_warning` | Akust. Signal bei Niveau-Warnung | Acoustic signal for level warning | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5419` | `type_current` | Aktuelle Pflegemethode (type current) | Current Type | Firmware | select |  |  | 7131 | ja | – | – | both |
| `5.5420` | `alarm_use_relay` | Ausgang [25] als Alarm-Relais | Use output [25] as alarm relay | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5421` | `out1_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 1) | Blocked when filter pump off (Output 1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5422` | `out2_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 2) | Blocked when filter pump off (Output 2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5423` | `out3_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 3) | Blocked when filter pump off (Output 3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5424` | `out4_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 4) | Blocked when filter pump off (Output 4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5425` | `pump_output_stop` | Relais-Ausgang 'Stopp' | Relay output 'Stop' | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5426` | `pump_signal` | Dauersignal / Impuls | Permanent signal / pulse | Firmware | select |  |  | 7388 | ja | – | – | both |
| `5.5427` | `pump_eco_normal_high` | Betriebsart Filterpumpe (pump eco normal high) | Filter pump Mode of Operation (pump eco normal high) | Firmware | select |  |  | 7393 | ja | ja | ja | both |
| `5.5428` | `pump_eco_normal` | Betriebsart Filterpumpe (pump eco normal) | Filter pump Mode of Operation (pump eco normal) | Firmware | select |  |  | 7393 | ja | – | – | both |
| `5.5429` | `pump_eco_high` | Betriebsart Filterpumpe (pump eco high) | Filter pump Mode of Operation (pump eco high) | Firmware | select |  |  | 7393 | ja | – | – | both |
| `5.5430` | `pump_normal_high` | Betriebsart Filterpumpe (pump normal high) | Filter pump Mode of Operation (pump normal high) | Firmware | select |  |  | 7393 | ja | – | – | both |
| `5.5431` | `pump_eco` | Betriebsart Filterpumpe (pump eco) | Filter pump Mode of Operation (pump eco) | Firmware | select |  |  | 7393 | ja | – | – | both |
| `5.5432` | `pump_normal` | Betriebsart Filterpumpe (pump normal) | Filter pump Mode of Operation (pump normal) | Firmware | select |  |  | 7393 | ja | – | – | both |
| `5.5433` | `out1_buttons` | Ausgang 1 Betriebsart | Output 1 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5434` | `out2_buttons` | Ausgang 2 Betriebsart | Output 2 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5435` | `out3_buttons` | Ausgang 3 Betriebsart | Output 3 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5436` | `out4_buttons` | Ausgang 4 Betriebsart | Output 4 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5437` | `flock_buttons` | Betriebsart Flockmatic (flock buttons) | Flockmatic Mode of Operation (flock buttons) | Firmware | select |  |  | 7407 | ja | – | – | both |
| `5.5438` | `menu_filter_pump_code` | Code für Menü Filterpumpe | Code for filter pump menu | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5439` | `pump_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (pump buttons in context menu) | Show Quick Buttons in context menu (pump buttons in context menu) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5440` | `pump_show_popups` | Sicherheitshinweise anzeigen (pump show popups) | Display safety notices (pump show popups) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5441` | `menu_out1_code` | Code für Konfig. Menü (menu out1 code) | Code for configuration menu (menu out1 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5442` | `out1_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 1) | Show Quick Buttons in context menu (Output 1) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5443` | `menu_out2_code` | Code für Konfig. Menü (menu out2 code) | Code for configuration menu (menu out2 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5444` | `out2_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 2) | Show Quick Buttons in context menu (Output 2) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5445` | `menu_out3_code` | Code für Konfig. Menü (menu out3 code) | Code for configuration menu (menu out3 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5446` | `out3_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 3) | Show Quick Buttons in context menu (Output 3) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5447` | `menu_out4_code` | Code für Konfig. Menü (menu out4 code) | Code for configuration menu (menu out4 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5448` | `out4_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 4) | Show Quick Buttons in context menu (Output 4) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5449` | `mode_menu_show_ph_button` | pH (mode menu show ph button) | pH (mode menu show ph button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5450` | `mode_menu_show_cl_button` | Cl (Chlor) (mode menu show cl button) | Cl (chlorine) (mode menu show cl button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5451` | `mode_menu_show_mv_button` | Redox (mV) (mode menu show mv button) | Redox (mV) (mode menu show mv button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5452` | `mode_menu_show_o2_button` | O2 (BayroSoft) (mode menu show o2 button) | O2 (BayroSoft) (mode menu show o2 button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5453` | `ph_context_show_button` | pH (ph context show button) | pH (ph context show button) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5454` | `cl_context_show_button` | Cl (Chlor) (cl context show button) | Cl (chlorine) (cl context show button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5455` | `mv_context_show_button` | Redox (mV) (mv context show button) | Redox (mV) (mv context show button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5456` | `o2_context_show_button` | O2 (BayroSoft) (o2 context show button) | O2 (BayroSoft) (o2 context show button) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5457` | `heating_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (heating buttons in context menu) | Show Quick Buttons in context menu (heating buttons in context menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5458` | `solar_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (solar buttons in context menu) | Show Quick Buttons in context menu (solar buttons in context menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5459` | `flock_mode_menu` | Flockmatic-Pumpe (flock mode menu) | Flockmatic pump (flock mode menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5460` | `flock_buttons_in_context_menu` | Flockmatic-Pumpe (flock buttons in context menu) | Flockmatic pump (flock buttons in context menu) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5461` | `context_menu_user_level` | Benutzer-Level für Kontext-Menüs | User level for context menus | Firmware | select |  |  | 7207 | ja | – | – | both |
| `5.5462` | `graph_email_cycle` | Übertragungszyklus | Transmission cycle | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5463` | `email_security` | Sicherheit (Verschlüsselung) | Security (encryption) | Firmware | select |  |  | 7431 | ja | – | – | both |
| `5.5464` | `out4_whirlpool_buttons` | Ausgang 4 Betriebsart (Whirlpool) | Output 4 mode (Whirlpool) | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5465` | `out4_heating_1` | Whirlpool aufheizen (1) | Heat whirlpool (1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5466` | `out4_heating_2` | Whirlpool aufheizen (2) | Heat whirlpool (2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5467` | `out4_heating_3` | Whirlpool aufheizen (3) | Heat whirlpool (3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5468` | `out4_heating_4` | Whirlpool aufheizen (4) | Heat whirlpool (4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5469` | `out4_heating_5` | Whirlpool aufheizen (5) | Heat whirlpool (5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5470` | `out4_heating_6` | Whirlpool aufheizen (6) | Heat whirlpool (6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5471` | `out4_heating_switch` | Externer Schalter heizt den Whirlpool auf | External switch heats whirlpool | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5472` | `out4_heating_timer` | Menü-Timer heizt den Whirlpool auf | Menu timer heats whirlpool | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5473` | `out4_pump_mode` | Betriebsart der Filterpumpe (Ausgang 4) | Filter pump mode (Output 4) | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5474` | `ph_intelligent_dostime` | Intelligenten Dosier-Alarm pH verwenden | Use intelligent dosing alarm pH | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5475` | `mv_intelligent_dostime` | Intelligenten Dosier-Alarm mV verwenden | Use intelligent dosing alarm mV | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5476` | `cl_intelligent_dostime` | Intelligenten Dosier-Alarm Cl verwenden | Use intelligent dosing alarm Cl | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5477` | `br_intelligent_dostime` | Intelligenten Dosier-Alarm Br verwenden | Use intelligent dosing alarm Br | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5478` | `webportal_active` | Webportal verwenden | Use Web portal | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5479` | `cl_display` | Aktive Chlor-Anzeigen | Active chlorine displays | Firmware | sensor |  |  | 7456 | ja | – | – | both |
| `5.5480` | `pump_switch_on_if_off_1` | Pumpe einschalten, falls aus (pump switch on if off 1) | Switch pump ON, if OFF (pump switch on if off 1) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5481` | `pump_switch_on_if_off_2` | Pumpe einschalten, falls aus (pump switch on if off 2) | Switch pump ON, if OFF (pump switch on if off 2) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5482` | `pump_switch_on_if_off_3` | Pumpe einschalten, falls aus (pump switch on if off 3) | Switch pump ON, if OFF (pump switch on if off 3) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5483` | `heating_on_output_2` | 2. Relais-Ausgang 'Heizen' | 2. Relay output 'Heating' | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5484` | `out5_active` | Verwende (Ausgang 5) | Use (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5485` | `out5_buttons` | Ausgang 5 Betriebsart | Output 5 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5486` | `out5_output` | Relais-Ausgang (5) | Relay output (5) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5487` | `out5_p1_input` | Verwendeter Schalt-Eingang (Ausgang 5) [5.5487] | Used switch input (Output 5) [5.5487] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5488` | `out5_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 5) | Type of external switch (Output 5) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5489` | `out5_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 5) [5.5489] | External switch on (Output 5) [5.5489] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5490` | `out5_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 5) [5.5490] | External switch off (Output 5) [5.5490] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5491` | `out5_p1_button` | Funktion des externen Tasters (Ausgang 5) [5.5491] | External push button function (Output 5) [5.5491] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5492` | `out5_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 5) | Blocked if missing flow (Output 5) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5493` | `out5_blocking_input` | Blockierung durch Eingang (Ausgang 5) | Blocking by input (Output 5) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5494` | `out5_blocking_input_state` | Blockierung wenn… (Ausgang 5) [5.5494] | Blocked if… (Output 5) [5.5494] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5495` | `out5_blocking_output` | Blockierung durch Ausgang (Ausgang 5) | Blocking by output (Output 5) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5496` | `out5_blocking_output_state` | Blockierung wenn… (Ausgang 5) [5.5496] | Blocked if… (Output 5) [5.5496] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5497` | `out5_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 5) | Blocked when filter pump off (Output 5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5498` | `out5_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 5) | Blocked in Eco mode (Output 5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5499` | `out5_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 5) | Blocked in Normal mode (Output 5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5500` | `out5_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 5) | Blocked in Increased mode (Output 5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5501` | `out5_day_of_week_1` | Ausgang 5 Zeitschaltuhr 1: Wochentage | Output 5 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5502` | `out5_day_of_week_2` | Ausgang 5 Zeitschaltuhr 2: Wochentage | Output 5 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5503` | `out5_day_of_week_3` | Ausgang 5 Zeitschaltuhr 3: Wochentage | Output 5 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5504` | `out5_day_of_week_4` | Ausgang 5 Zeitschaltuhr 4: Wochentage | Output 5 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5505` | `out5_day_of_week_5` | Ausgang 5 Zeitschaltuhr 5: Wochentage | Output 5 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5506` | `out5_day_of_week_6` | Ausgang 5 Zeitschaltuhr 6: Wochentage | Output 5 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5507` | `out5_1_interval` | Intervall-Betrieb (1) (Ausgang 5) | Interval mode (1) (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5508` | `out5_2_interval` | Intervall-Betrieb (2) (Ausgang 5) | Interval mode (2) (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5509` | `out5_3_interval` | Intervall-Betrieb (3) (Ausgang 5) | Interval mode (3) (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5510` | `out5_4_interval` | Intervall-Betrieb (4) (Ausgang 5) | Interval mode (4) (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5511` | `out5_5_interval` | Intervall-Betrieb (5) (Ausgang 5) | Interval mode (5) (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5512` | `out5_6_interval` | Intervall-Betrieb (6) (Ausgang 5) | Interval mode (6) (Output 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5513` | `out5_remote` | Fernzugriff (Ausgang 5) | Remote access (Output 5) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5514` | `out5_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 5) | Show Quick Buttons in Mode menu (Output 5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5515` | `out5_show_popups` | Sicherheitshinweise anzeigen (Ausgang 5) | Display safety notices (Output 5) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5516` | `menu_out5_code` | Code für Konfig. Menü (menu out5 code) | Code for configuration menu (menu out5 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5517` | `out5_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 5) | Show Quick Buttons in context menu (Output 5) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5518` | `out6_active` | Verwende (Ausgang 6) | Use (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5519` | `out6_buttons` | Ausgang 6 Betriebsart | Output 6 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5520` | `out6_output` | Relais-Ausgang (6) | Relay output (6) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5521` | `out6_p1_input` | Verwendeter Schalt-Eingang (Ausgang 6) [5.5521] | Used switch input (Output 6) [5.5521] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5522` | `out6_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 6) | Type of external switch (Output 6) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5523` | `out6_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 6) [5.5523] | External switch on (Output 6) [5.5523] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5524` | `out6_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 6) [5.5524] | External switch off (Output 6) [5.5524] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5525` | `out6_p1_button` | Funktion des externen Tasters (Ausgang 6) [5.5525] | External push button function (Output 6) [5.5525] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5526` | `out6_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 6) | Blocked if missing flow (Output 6) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5527` | `out6_blocking_input` | Blockierung durch Eingang (Ausgang 6) | Blocking by input (Output 6) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5528` | `out6_blocking_input_state` | Blockierung wenn… (Ausgang 6) [5.5528] | Blocked if… (Output 6) [5.5528] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5529` | `out6_blocking_output` | Blockierung durch Ausgang (Ausgang 6) | Blocking by output (Output 6) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5530` | `out6_blocking_output_state` | Blockierung wenn… (Ausgang 6) [5.5530] | Blocked if… (Output 6) [5.5530] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5531` | `out6_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 6) | Blocked when filter pump off (Output 6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5532` | `out6_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 6) | Blocked in Eco mode (Output 6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5533` | `out6_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 6) | Blocked in Normal mode (Output 6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5534` | `out6_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 6) | Blocked in Increased mode (Output 6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5535` | `out6_day_of_week_1` | Ausgang 6 Zeitschaltuhr 1: Wochentage | Output 6 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5536` | `out6_day_of_week_2` | Ausgang 6 Zeitschaltuhr 2: Wochentage | Output 6 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5537` | `out6_day_of_week_3` | Ausgang 6 Zeitschaltuhr 3: Wochentage | Output 6 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5538` | `out6_day_of_week_4` | Ausgang 6 Zeitschaltuhr 4: Wochentage | Output 6 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5539` | `out6_day_of_week_5` | Ausgang 6 Zeitschaltuhr 5: Wochentage | Output 6 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5540` | `out6_day_of_week_6` | Ausgang 6 Zeitschaltuhr 6: Wochentage | Output 6 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5541` | `out6_1_interval` | Intervall-Betrieb (1) (Ausgang 6) | Interval mode (1) (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5542` | `out6_2_interval` | Intervall-Betrieb (2) (Ausgang 6) | Interval mode (2) (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5543` | `out6_3_interval` | Intervall-Betrieb (3) (Ausgang 6) | Interval mode (3) (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5544` | `out6_4_interval` | Intervall-Betrieb (4) (Ausgang 6) | Interval mode (4) (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5545` | `out6_5_interval` | Intervall-Betrieb (5) (Ausgang 6) | Interval mode (5) (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5546` | `out6_6_interval` | Intervall-Betrieb (6) (Ausgang 6) | Interval mode (6) (Output 6) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5547` | `out6_remote` | Fernzugriff (Ausgang 6) | Remote access (Output 6) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5548` | `out6_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 6) | Show Quick Buttons in Mode menu (Output 6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5549` | `out6_show_popups` | Sicherheitshinweise anzeigen (Ausgang 6) | Display safety notices (Output 6) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5550` | `menu_out6_code` | Code für Konfig. Menü (menu out6 code) | Code for configuration menu (menu out6 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5551` | `out6_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 6) | Show Quick Buttons in context menu (Output 6) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5552` | `out7_active` | Verwende (Ausgang 7) | Use (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5553` | `out7_buttons` | Ausgang 7 Betriebsart | Output 7 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5554` | `out7_output` | Relais-Ausgang (7) | Relay output (7) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5555` | `out7_p1_input` | Verwendeter Schalt-Eingang (Ausgang 7) [5.5555] | Used switch input (Output 7) [5.5555] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5556` | `out7_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 7) | Type of external switch (Output 7) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5557` | `out7_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 7) [5.5557] | External switch on (Output 7) [5.5557] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5558` | `out7_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 7) [5.5558] | External switch off (Output 7) [5.5558] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5559` | `out7_p1_button` | Funktion des externen Tasters (Ausgang 7) [5.5559] | External push button function (Output 7) [5.5559] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5560` | `out7_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 7) | Blocked if missing flow (Output 7) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5561` | `out7_blocking_input` | Blockierung durch Eingang (Ausgang 7) | Blocking by input (Output 7) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5562` | `out7_blocking_input_state` | Blockierung wenn… (Ausgang 7) [5.5562] | Blocked if… (Output 7) [5.5562] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5563` | `out7_blocking_output` | Blockierung durch Ausgang (Ausgang 7) | Blocking by output (Output 7) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5564` | `out7_blocking_output_state` | Blockierung wenn… (Ausgang 7) [5.5564] | Blocked if… (Output 7) [5.5564] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5565` | `out7_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 7) | Blocked when filter pump off (Output 7) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5566` | `out7_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 7) | Blocked in Eco mode (Output 7) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5567` | `out7_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 7) | Blocked in Normal mode (Output 7) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5568` | `out7_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 7) | Blocked in Increased mode (Output 7) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5569` | `out7_day_of_week_1` | Ausgang 7 Zeitschaltuhr 1: Wochentage | Output 7 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5570` | `out7_day_of_week_2` | Ausgang 7 Zeitschaltuhr 2: Wochentage | Output 7 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5571` | `out7_day_of_week_3` | Ausgang 7 Zeitschaltuhr 3: Wochentage | Output 7 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5572` | `out7_day_of_week_4` | Ausgang 7 Zeitschaltuhr 4: Wochentage | Output 7 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5573` | `out7_day_of_week_5` | Ausgang 7 Zeitschaltuhr 5: Wochentage | Output 7 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5574` | `out7_day_of_week_6` | Ausgang 7 Zeitschaltuhr 6: Wochentage | Output 7 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5575` | `out7_1_interval` | Intervall-Betrieb (1) (Ausgang 7) | Interval mode (1) (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5576` | `out7_2_interval` | Intervall-Betrieb (2) (Ausgang 7) | Interval mode (2) (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5577` | `out7_3_interval` | Intervall-Betrieb (3) (Ausgang 7) | Interval mode (3) (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5578` | `out7_4_interval` | Intervall-Betrieb (4) (Ausgang 7) | Interval mode (4) (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5579` | `out7_5_interval` | Intervall-Betrieb (5) (Ausgang 7) | Interval mode (5) (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5580` | `out7_6_interval` | Intervall-Betrieb (6) (Ausgang 7) | Interval mode (6) (Output 7) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5581` | `out7_remote` | Fernzugriff (Ausgang 7) | Remote access (Output 7) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5582` | `out7_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 7) | Show Quick Buttons in Mode menu (Output 7) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5583` | `out7_show_popups` | Sicherheitshinweise anzeigen (Ausgang 7) | Display safety notices (Output 7) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5584` | `menu_out7_code` | Code für Konfig. Menü (menu out7 code) | Code for configuration menu (menu out7 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5585` | `out7_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 7) | Show Quick Buttons in context menu (Output 7) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5586` | `out8_active` | Verwende (Ausgang 8) | Use (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5587` | `out8_buttons` | Ausgang 8 Betriebsart | Output 8 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5588` | `out8_output` | Relais-Ausgang (8) | Relay output (8) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5589` | `out8_p1_input` | Verwendeter Schalt-Eingang (Ausgang 8) [5.5589] | Used switch input (Output 8) [5.5589] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5590` | `out8_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 8) | Type of external switch (Output 8) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5591` | `out8_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 8) [5.5591] | External switch on (Output 8) [5.5591] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5592` | `out8_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 8) [5.5592] | External switch off (Output 8) [5.5592] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5593` | `out8_p1_button` | Funktion des externen Tasters (Ausgang 8) [5.5593] | External push button function (Output 8) [5.5593] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5594` | `out8_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 8) | Blocked if missing flow (Output 8) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5595` | `out8_blocking_input` | Blockierung durch Eingang (Ausgang 8) | Blocking by input (Output 8) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5596` | `out8_blocking_input_state` | Blockierung wenn… (Ausgang 8) [5.5596] | Blocked if… (Output 8) [5.5596] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5597` | `out8_blocking_output` | Blockierung durch Ausgang (Ausgang 8) | Blocking by output (Output 8) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5598` | `out8_blocking_output_state` | Blockierung wenn… (Ausgang 8) [5.5598] | Blocked if… (Output 8) [5.5598] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5599` | `out8_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 8) | Blocked when filter pump off (Output 8) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5600` | `out8_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 8) | Blocked in Eco mode (Output 8) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5601` | `out8_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 8) | Blocked in Normal mode (Output 8) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5602` | `out8_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 8) | Blocked in Increased mode (Output 8) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5603` | `out8_day_of_week_1` | Ausgang 8 Zeitschaltuhr 1: Wochentage | Output 8 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5604` | `out8_day_of_week_2` | Ausgang 8 Zeitschaltuhr 2: Wochentage | Output 8 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5605` | `out8_day_of_week_3` | Ausgang 8 Zeitschaltuhr 3: Wochentage | Output 8 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5606` | `out8_day_of_week_4` | Ausgang 8 Zeitschaltuhr 4: Wochentage | Output 8 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5607` | `out8_day_of_week_5` | Ausgang 8 Zeitschaltuhr 5: Wochentage | Output 8 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5608` | `out8_day_of_week_6` | Ausgang 8 Zeitschaltuhr 6: Wochentage | Output 8 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5609` | `out8_1_interval` | Intervall-Betrieb (1) (Ausgang 8) | Interval mode (1) (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5610` | `out8_2_interval` | Intervall-Betrieb (2) (Ausgang 8) | Interval mode (2) (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5611` | `out8_3_interval` | Intervall-Betrieb (3) (Ausgang 8) | Interval mode (3) (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5612` | `out8_4_interval` | Intervall-Betrieb (4) (Ausgang 8) | Interval mode (4) (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5613` | `out8_5_interval` | Intervall-Betrieb (5) (Ausgang 8) | Interval mode (5) (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5614` | `out8_6_interval` | Intervall-Betrieb (6) (Ausgang 8) | Interval mode (6) (Output 8) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5615` | `out8_remote` | Fernzugriff (Ausgang 8) | Remote access (Output 8) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5616` | `out8_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 8) | Show Quick Buttons in Mode menu (Output 8) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5617` | `out8_show_popups` | Sicherheitshinweise anzeigen (Ausgang 8) | Display safety notices (Output 8) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5618` | `menu_out8_code` | Code für Konfig. Menü (menu out8 code) | Code for configuration menu (menu out8 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5619` | `out8_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 8) | Show Quick Buttons in context menu (Output 8) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5620` | `out9_active` | Verwende (Ausgang 9) | Use (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5621` | `out9_buttons` | Ausgang 9 Betriebsart | Output 9 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5622` | `out9_output` | Relais-Ausgang (9) | Relay output (9) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5623` | `out9_p1_input` | Verwendeter Schalt-Eingang (Ausgang 9) [5.5623] | Used switch input (Output 9) [5.5623] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5624` | `out9_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 9) | Type of external switch (Output 9) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5625` | `out9_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 9) [5.5625] | External switch on (Output 9) [5.5625] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5626` | `out9_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 9) [5.5626] | External switch off (Output 9) [5.5626] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5627` | `out9_p1_button` | Funktion des externen Tasters (Ausgang 9) [5.5627] | External push button function (Output 9) [5.5627] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5628` | `out9_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 9) | Blocked if missing flow (Output 9) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5629` | `out9_blocking_input` | Blockierung durch Eingang (Ausgang 9) | Blocking by input (Output 9) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5630` | `out9_blocking_input_state` | Blockierung wenn… (Ausgang 9) [5.5630] | Blocked if… (Output 9) [5.5630] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5631` | `out9_blocking_output` | Blockierung durch Ausgang (Ausgang 9) | Blocking by output (Output 9) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5632` | `out9_blocking_output_state` | Blockierung wenn… (Ausgang 9) [5.5632] | Blocked if… (Output 9) [5.5632] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5633` | `out9_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 9) | Blocked when filter pump off (Output 9) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5634` | `out9_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 9) | Blocked in Eco mode (Output 9) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5635` | `out9_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 9) | Blocked in Normal mode (Output 9) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5636` | `out9_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 9) | Blocked in Increased mode (Output 9) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5637` | `out9_day_of_week_1` | Ausgang 9 Zeitschaltuhr 1: Wochentage | Output 9 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5638` | `out9_day_of_week_2` | Ausgang 9 Zeitschaltuhr 2: Wochentage | Output 9 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5639` | `out9_day_of_week_3` | Ausgang 9 Zeitschaltuhr 3: Wochentage | Output 9 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5640` | `out9_day_of_week_4` | Ausgang 9 Zeitschaltuhr 4: Wochentage | Output 9 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5641` | `out9_day_of_week_5` | Ausgang 9 Zeitschaltuhr 5: Wochentage | Output 9 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5642` | `out9_day_of_week_6` | Ausgang 9 Zeitschaltuhr 6: Wochentage | Output 9 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5643` | `out9_1_interval` | Intervall-Betrieb (1) (Ausgang 9) | Interval mode (1) (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5644` | `out9_2_interval` | Intervall-Betrieb (2) (Ausgang 9) | Interval mode (2) (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5645` | `out9_3_interval` | Intervall-Betrieb (3) (Ausgang 9) | Interval mode (3) (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5646` | `out9_4_interval` | Intervall-Betrieb (4) (Ausgang 9) | Interval mode (4) (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5647` | `out9_5_interval` | Intervall-Betrieb (5) (Ausgang 9) | Interval mode (5) (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5648` | `out9_6_interval` | Intervall-Betrieb (6) (Ausgang 9) | Interval mode (6) (Output 9) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5649` | `out9_remote` | Fernzugriff (Ausgang 9) | Remote access (Output 9) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5650` | `out9_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 9) | Show Quick Buttons in Mode menu (Output 9) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5651` | `out9_show_popups` | Sicherheitshinweise anzeigen (Ausgang 9) | Display safety notices (Output 9) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5652` | `menu_out9_code` | Code für Konfig. Menü (menu out9 code) | Code for configuration menu (menu out9 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5653` | `out9_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 9) | Show Quick Buttons in context menu (Output 9) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5654` | `out10_active` | Verwende (Ausgang 10) | Use (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5655` | `out10_buttons` | Ausgang 10 Betriebsart | Output 10 mode | Firmware | select |  |  | 7407 | ja | ja | ja | both |
| `5.5656` | `out10_output` | Relais-Ausgang (10) | Relay output (10) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5657` | `out10_p1_input` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5657] | Used switch input (Output 10) [5.5657] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5658` | `out10_p1_switch_type` | Typ des externen Schalters / Tasters (Ausgang 10) | Type of external switch (Output 10) | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5659` | `out10_p1_action_if_cond_true` | Externer Schalter ein (Ausgang 10) [5.5659] | External switch on (Output 10) [5.5659] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5660` | `out10_p1_action_if_cond_false` | Externer Schalter aus (Ausgang 10) [5.5660] | External switch off (Output 10) [5.5660] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5661` | `out10_p1_button` | Funktion des externen Tasters (Ausgang 10) [5.5661] | External push button function (Output 10) [5.5661] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5662` | `out10_flow_blocking` | Blockierung bei fehlendem Durchfluss (Ausgang 10) | Blocked if missing flow (Output 10) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5663` | `out10_blocking_input` | Blockierung durch Eingang (Ausgang 10) | Blocking by input (Output 10) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5664` | `out10_blocking_input_state` | Blockierung wenn… (Ausgang 10) [5.5664] | Blocked if… (Output 10) [5.5664] | Firmware | select |  |  | 7288 | ja | – | – | both |
| `5.5665` | `out10_blocking_output` | Blockierung durch Ausgang (Ausgang 10) | Blocking by output (Output 10) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5666` | `out10_blocking_output_state` | Blockierung wenn… (Ausgang 10) [5.5666] | Blocked if… (Output 10) [5.5666] | Firmware | select |  |  | 7291 | ja | – | – | both |
| `5.5667` | `out10_blocking_pump_off` | Blockierung bei 'Filterpumpe aus' (Ausgang 10) | Blocked when filter pump off (Output 10) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5668` | `out10_blocking_pump_eco` | Blockierung bei 'Eco-Betrieb' (Ausgang 10) | Blocked in Eco mode (Output 10) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5669` | `out10_blocking_pump_normal` | Blockierung bei 'Normal-Betrieb' (Ausgang 10) | Blocked in Normal mode (Output 10) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5670` | `out10_blocking_pump_high` | Blockierung bei 'Erhöhter Leistung' (Ausgang 10) | Blocked in Increased mode (Output 10) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5671` | `out10_day_of_week_1` | Ausgang 10 Zeitschaltuhr 1: Wochentage | Output 10 timer 1: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5672` | `out10_day_of_week_2` | Ausgang 10 Zeitschaltuhr 2: Wochentage | Output 10 timer 2: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5673` | `out10_day_of_week_3` | Ausgang 10 Zeitschaltuhr 3: Wochentage | Output 10 timer 3: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5674` | `out10_day_of_week_4` | Ausgang 10 Zeitschaltuhr 4: Wochentage | Output 10 timer 4: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5675` | `out10_day_of_week_5` | Ausgang 10 Zeitschaltuhr 5: Wochentage | Output 10 timer 5: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5676` | `out10_day_of_week_6` | Ausgang 10 Zeitschaltuhr 6: Wochentage | Output 10 timer 6: weekdays | Firmware | text |  |  | 7546 | ja | ja | ja | both |
| `5.5677` | `out10_1_interval` | Intervall-Betrieb (1) (Ausgang 10) | Interval mode (1) (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5678` | `out10_2_interval` | Intervall-Betrieb (2) (Ausgang 10) | Interval mode (2) (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5679` | `out10_3_interval` | Intervall-Betrieb (3) (Ausgang 10) | Interval mode (3) (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5680` | `out10_4_interval` | Intervall-Betrieb (4) (Ausgang 10) | Interval mode (4) (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5681` | `out10_5_interval` | Intervall-Betrieb (5) (Ausgang 10) | Interval mode (5) (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5682` | `out10_6_interval` | Intervall-Betrieb (6) (Ausgang 10) | Interval mode (6) (Output 10) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5683` | `out10_remote` | Fernzugriff (Ausgang 10) | Remote access (Output 10) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5684` | `out10_mode_menu` | Schnell-Schaltflächen im Mode-Menü (Ausgang 10) | Show Quick Buttons in Mode menu (Output 10) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5685` | `out10_show_popups` | Sicherheitshinweise anzeigen (Ausgang 10) | Display safety notices (Output 10) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5686` | `menu_out10_code` | Code für Konfig. Menü (menu out10 code) | Code for configuration menu (menu out10 code) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5687` | `out10_buttons_in_context_menu` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 10) | Show Quick Buttons in context menu (Output 10) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5688` | `backwash_active` | Verwende Rückspülung | Use backwash | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5689` | `backwash_buttons_4` | Betriebsart (backwash buttons 4) | Mode of Operation (backwash buttons 4) | Firmware | select |  |  | 7407 | ja | – | – | both |
| `5.5690` | `backwash_output` | Relais-Ausgang Rückspülen | Relay output backwash | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5691` | `rinse_output` | Relais-Ausgang Klarspülen (optional) | Relay output rinse (optional) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5692` | `backwash_pump_mode` | Betriebsart Filterpumpe Rückspülen | Filter pump mode backwash | Firmware | select |  |  | 7242 | ja | – | – | both |
| `5.5693` | `rinse_pump_mode` | Betriebsart Filterpumpe Klarspülen | Filter pump mode rinse | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5694` | `backwash_day_of_week` | Wochentag(e) | Day(s) of the Week | Firmware | sensor |  |  | 7025 | ja | – | – | both |
| `5.5695` | `backwash_cycle` | Zyklus für automatische Rückspülung | Automatic backwash cycle | Firmware | select |  |  | 7467 | ja | – | – | both |
| `5.5696` | `heating_activates_pump` | Heizung schaltet Filterpumpe ein | Heating activates filter pump | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5697` | `heating_pump_mode` | Betriebsart Filterpumpe bei Heizungsbetrieb | Filter pump mode in heating operation | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5698` | `solar_activates_pump` | Solar schaltet Filterpumpe ein | Solar activates filter pump | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5699` | `solar_pump_mode` | Betriebsart Filterpumpe bei Solarbetrieb | Filter pump mode in solar operation | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5700` | `out6_output_2` | 2. Relais-Ausgang (6) | 2. Relay output (6) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5701` | `out6_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 6) | Block dosing depending on output (Output 6) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5702` | `out6_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 6) | Block dosing if output is... (Output 6) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5703` | `out6_high_temp_action` | Reaktion bei Temperatur-Überschreitung | Reaction at high temperatures | Firmware | select |  |  | 7470 | ja | – | – | both |
| `5.5704` | `out6_low_temp_action` | Reaktion bei Temperatur-Unterschreitung | Reaction at low temperatures | Firmware | select |  |  | 7470 | ja | – | – | both |
| `5.5705` | `current_out_dos_ph` | Stromausgang Dos. pH- | Current output dos. pH- | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5706` | `current_out_dos_mv` | Stromausgang Dos. mV | Current output dos. mV | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5707` | `current_out_dos_cl` | Stromausgang Dos. Cl | Current output dos. Cl | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5708` | `current_out_dos_ph_plus` | Stromausgang Dos. pH+ | Current output dos. pH+ | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5709` | `url_login_active_1` | Login per URL erlauben (url login active 1) | Allow login with URL (url login active 1) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5710` | `url_login_active_2` | Login per URL erlauben (url login active 2) | Allow login with URL (url login active 2) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5711` | `url_login_active_3` | Login per URL erlauben (url login active 3) | Allow login with URL (url login active 3) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5712` | `url_login_active_4` | Login per URL erlauben (url login active 4) | Allow login with URL (url login active 4) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5713` | `url_login_active_5` | Login per URL erlauben (url login active 5) | Allow login with URL (url login active 5) | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5714` | `whirlpool_blocks_dosing` | Whirlpool blockiert Dosierung | Whirlpool blocks dosing | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5715` | `heating_flow_blocking` | Blockierung bei fehlendem Durchfluss (heating flow blocking) | Blocked if missing flow (heating flow blocking) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5716` | `solar_flow_blocking` | Blockierung bei fehlendem Durchfluss (solar flow blocking) | Blocked if missing flow (solar flow blocking) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5717` | `pump_switch1_output` | Anderer Ausgang (pump switch1 output) | Other Output (pump switch1 output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5718` | `pump_switch2_output` | Anderer Ausgang (pump switch2 output) | Other Output (pump switch2 output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5719` | `pump_switch3_output` | Anderer Ausgang (pump switch3 output) | Other Output (pump switch3 output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5720` | `pump_switch4_type` | Typ des externen Schalters / Tasters 4 | Type of switching program 4 | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5721` | `pump_switch4_input` | Externer Schalter 4 (Filterpumpe) | External switch 4 (Filter pump) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5722` | `pump_switch4_output` | Anderer Ausgang (pump switch4 output) | Other Output (pump switch4 output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5723` | `pump_button4` | Funktion des externen Tasters 4 | External push button 4 function | Firmware | select |  |  | 7296 | ja | – | – | both |
| `5.5724` | `pump_switch4_on` | Externer Schalter 4 ein | External switch 4 on | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5725` | `pump_switch4_off` | Externer Schalter 4 aus | External switch 4 off | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5726` | `pump_switch_on_if_off_4` | Pumpe einschalten, falls aus (pump switch on if off 4) | Switch pump ON, if OFF (pump switch on if off 4) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5727` | `pump_switch5_type` | Typ des externen Schalters / Tasters 5 | Type of switching program 5 | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5728` | `pump_switch5_input` | Externer Schalter 5 (Filterpumpe) | External switch 5 (Filter pump) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5729` | `pump_switch5_output` | Anderer Ausgang (pump switch5 output) | Other Output (pump switch5 output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5730` | `pump_button5` | Funktion des externen Tasters 5 | External push button 5 function | Firmware | select |  |  | 7296 | ja | – | – | both |
| `5.5731` | `pump_switch5_on` | Externer Schalter 5 ein | External switch 5 on | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5732` | `pump_switch5_off` | Externer Schalter 5 aus | External switch 5 off | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5733` | `pump_switch_on_if_off_5` | Pumpe einschalten, falls aus (pump switch on if off 5) | Switch pump ON, if OFF (pump switch on if off 5) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5734` | `pump_switch6_type` | Typ des externen Schalters / Tasters 6 | Type of switching program 6 | Firmware | select |  |  | 7217 | ja | – | – | both |
| `5.5735` | `pump_switch6_input` | Externer Schalter 6 (Filterpumpe) | External switch 6 (Filter pump) | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5736` | `pump_switch6_output` | Anderer Ausgang (pump switch6 output) | Other Output (pump switch6 output) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5737` | `pump_button6` | Funktion des externen Tasters 6 | External push button 6 function | Firmware | select |  |  | 7296 | ja | – | – | both |
| `5.5738` | `pump_switch6_on` | Externer Schalter 6 ein | External switch 6 on | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5739` | `pump_switch6_off` | Externer Schalter 6 aus | External switch 6 off | Firmware | select |  |  | 7295 | ja | – | – | both |
| `5.5740` | `pump_switch_on_if_off_6` | Pumpe einschalten, falls aus (pump switch on if off 6) | Switch pump ON, if OFF (pump switch on if off 6) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5741` | `bayrosoft_version` | Verwendetes Produkt | Product used | Firmware | select |  |  | 7475 | ja | – | – | both |
| `5.5742` | `t1_noise_filter` | Störungsfilter für T1 aktivieren | Activate noise filter for T1 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5743` | `t2_noise_filter` | Störungsfilter für T2 aktivieren | Activate noise filter for T2 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5744` | `t3_noise_filter` | Störungsfilter für T3 aktivieren | Activate noise filter for T3 | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5745` | `out1_contact_type` | Kontakt-Typ (Ausgang 1) | Type of contact (Output 1) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5746` | `out2_contact_type` | Kontakt-Typ (Ausgang 2) | Type of contact (Output 2) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5747` | `out3_contact_type` | Kontakt-Typ (Ausgang 3) | Type of contact (Output 3) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5748` | `out4_contact_type` | Kontakt-Typ (Ausgang 4) | Type of contact (Output 4) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5749` | `out5_contact_type` | Kontakt-Typ (Ausgang 5) | Type of contact (Output 5) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5750` | `out6_contact_type` | Kontakt-Typ (Ausgang 6) | Type of contact (Output 6) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5751` | `out7_contact_type` | Kontakt-Typ (Ausgang 7) | Type of contact (Output 7) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5752` | `out8_contact_type` | Kontakt-Typ (Ausgang 8) | Type of contact (Output 8) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5753` | `out9_contact_type` | Kontakt-Typ (Ausgang 9) | Type of contact (Output 9) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5754` | `out10_contact_type` | Kontakt-Typ (Ausgang 10) | Type of contact (Output 10) | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5755` | `pump_contact_type` | Kontakt-Typ Filterpumpe | Filter pump type of contact | Firmware | select |  |  | 7477 | ja | – | – | both |
| `5.5756` | `mv_upper_al_blocks_cl_dosing` | Oberer Alarm mV blockiert Cl-Dosieung | Upper al. mV blocks Cl dosing | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5757` | `current_out_clt` | Stromausgang Gesamtchlor | Current output total chlorine | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5758` | `current_out_clc` | Stromausgang gebundenes Chlor | Current output combined chlorine | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5759` | `out1_p1_type` | Programm-Typ (Ausgang 1) [5.5759] | Type of program (Output 1) [5.5759] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5764` | `out1_p1_output` | Anderer Ausgang (Ausgang 1) [5.5764] | Other Output (Output 1) [5.5764] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5765` | `out1_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 1) [5.5765] | Other output ON => (Output 1) [5.5765] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5766` | `out1_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 1) [5.5766] | Other output OFF => (Output 1) [5.5766] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5767` | `out1_p2_type` | Programm-Typ (Ausgang 1) [5.5767] | Type of program (Output 1) [5.5767] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5768` | `out1_p2_input` | Verwendeter Schalt-Eingang (Ausgang 1) [5.5768] | Used switch input (Output 1) [5.5768] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5769` | `out1_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 1) [5.5769] | External switch on (Output 1) [5.5769] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5770` | `out1_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 1) [5.5770] | External switch off (Output 1) [5.5770] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5771` | `out1_p2_button` | Funktion des externen Tasters (Ausgang 1) [5.5771] | External push button function (Output 1) [5.5771] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5772` | `out1_p2_output` | Anderer Ausgang (Ausgang 1) [5.5772] | Other Output (Output 1) [5.5772] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5773` | `out1_p2_other_output_on` | Anderer Ausgang EIN => (Ausgang 1) [5.5773] | Other output ON => (Output 1) [5.5773] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5774` | `out1_p2_other_output_off` | Anderer Ausgang AUS => (Ausgang 1) [5.5774] | Other output OFF => (Output 1) [5.5774] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5775` | `out1_p3_type` | Programm-Typ (Ausgang 1) [5.5775] | Type of program (Output 1) [5.5775] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5776` | `out1_p3_input` | Verwendeter Schalt-Eingang (Ausgang 1) [5.5776] | Used switch input (Output 1) [5.5776] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5777` | `out1_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 1) [5.5777] | External switch on (Output 1) [5.5777] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5778` | `out1_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 1) [5.5778] | External switch off (Output 1) [5.5778] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5779` | `out1_p3_button` | Funktion des externen Tasters (Ausgang 1) [5.5779] | External push button function (Output 1) [5.5779] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5780` | `out1_p3_output` | Anderer Ausgang (Ausgang 1) [5.5780] | Other Output (Output 1) [5.5780] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5781` | `out1_p3_other_output_on` | Anderer Ausgang EIN => (Ausgang 1) [5.5781] | Other output ON => (Output 1) [5.5781] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5782` | `out1_p3_other_output_off` | Anderer Ausgang AUS => (Ausgang 1) [5.5782] | Other output OFF => (Output 1) [5.5782] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5783` | `out2_p1_type` | Programm-Typ (Ausgang 2) [5.5783] | Type of program (Output 2) [5.5783] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5784` | `out2_p1_output` | Anderer Ausgang (Ausgang 2) [5.5784] | Other Output (Output 2) [5.5784] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5785` | `out2_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 2) [5.5785] | Other output ON => (Output 2) [5.5785] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5786` | `out2_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 2) [5.5786] | Other output OFF => (Output 2) [5.5786] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5787` | `out3_p1_type` | Programm-Typ (Ausgang 3) [5.5787] | Type of program (Output 3) [5.5787] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5788` | `out3_p1_output` | Anderer Ausgang (Ausgang 3) [5.5788] | Other Output (Output 3) [5.5788] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5789` | `out3_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 3) | Other output ON => (Output 3) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5790` | `out3_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 3) | Other output OFF => (Output 3) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5791` | `out4_p1_type` | Programm-Typ (Ausgang 4) [5.5791] | Type of program (Output 4) [5.5791] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5792` | `out4_p1_output` | Anderer Ausgang (Ausgang 4) [5.5792] | Other Output (Output 4) [5.5792] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5793` | `out4_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 4) | Other output ON => (Output 4) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5794` | `out4_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 4) | Other output OFF => (Output 4) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5795` | `out5_p1_type` | Programm-Typ (Ausgang 5) [5.5795] | Type of program (Output 5) [5.5795] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5796` | `out5_p1_output` | Anderer Ausgang (Ausgang 5) [5.5796] | Other Output (Output 5) [5.5796] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5797` | `out5_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 5) | Other output ON => (Output 5) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5798` | `out5_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 5) | Other output OFF => (Output 5) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5799` | `out6_p1_type` | Programm-Typ (Ausgang 6) [5.5799] | Type of program (Output 6) [5.5799] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5800` | `out6_p1_output` | Anderer Ausgang (Ausgang 6) [5.5800] | Other Output (Output 6) [5.5800] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5801` | `out6_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 6) | Other output ON => (Output 6) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5802` | `out6_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 6) | Other output OFF => (Output 6) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5803` | `out7_p1_type` | Programm-Typ (Ausgang 7) [5.5803] | Type of program (Output 7) [5.5803] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5804` | `out7_p1_output` | Anderer Ausgang (Ausgang 7) [5.5804] | Other Output (Output 7) [5.5804] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5805` | `out7_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 7) | Other output ON => (Output 7) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5806` | `out7_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 7) | Other output OFF => (Output 7) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5807` | `out8_p1_type` | Programm-Typ (Ausgang 8) [5.5807] | Type of program (Output 8) [5.5807] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5808` | `out8_p1_output` | Anderer Ausgang (Ausgang 8) [5.5808] | Other Output (Output 8) [5.5808] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5809` | `out8_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 8) | Other output ON => (Output 8) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5810` | `out8_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 8) | Other output OFF => (Output 8) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5811` | `out9_p1_type` | Programm-Typ (Ausgang 9) [5.5811] | Type of program (Output 9) [5.5811] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5812` | `out9_p1_output` | Anderer Ausgang (Ausgang 9) [5.5812] | Other Output (Output 9) [5.5812] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5813` | `out9_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 9) | Other output ON => (Output 9) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5814` | `out9_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 9) | Other output OFF => (Output 9) | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5815` | `out10_p1_type` | Programm-Typ (Ausgang 10) [5.5815] | Type of program (Output 10) [5.5815] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5816` | `out10_p1_output` | Anderer Ausgang (Ausgang 10) [5.5816] | Other Output (Output 10) [5.5816] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5817` | `out10_p1_other_output_on` | Anderer Ausgang EIN => (Ausgang 10) [5.5817] | Other output ON => (Output 10) [5.5817] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5818` | `out10_p1_other_output_off` | Anderer Ausgang AUS => (Ausgang 10) [5.5818] | Other output OFF => (Output 10) [5.5818] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5819` | `inverse_level_switch` | Niveau invertiert (leer=geschlossen) | Inverse level switches ( empty = closed ) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5820` | `btc_refill_output` | Schaltausgang für Nachspeisung | Switch output for replenishment | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5821` | `btc_refill_block_dosing` | Dosierung bei Nachspeisung blockieren | Block dosing during replenishment | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5822` | `btc_overflow_pump_mode` | Betriebsart der Filterpumpe (btc overflow pump mode) | Pump mode in overflow protection | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5823` | `btc_active` | Verwende Schwallwasserbehältersteuerung | Use Balance Tank Control | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5824` | `btc_refill_active` | Verwende Nachspeisung | Use replenishment function | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5825` | `btc_dry_run_active` | Verwende Trockenlaufschutz | Use dry-run protection | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5826` | `btc_overflow_active` | Verwende Überlaufschutz | Use overflow protection | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.5827` | `email_account_type` | E-Mails senden | Send e-mails | Firmware | select |  |  | 7485 | ja | – | – | both |
| `5.5828` | `email_security_wp` | Webportal E-Mail Sicherheit (Verschlüsselung) | Web portal e-mail security (encryption) | Firmware | select |  |  | 7486 | ja | – | – | both |
| `5.5829` | `ph_product` | Verwendetes pH-Minus Produkt | pH-Minus product | Firmware | select |  |  | 7487 | ja | – | – | both |
| `5.5830` | `current_out_cl_ua` | Stromausgang µA Signal Cl | Current output µA signal Cl | Firmware | select |  |  | 7238 | ja | – | – | both |
| `5.5831` | `pool_type` | Beckentyp | Type of pool | Firmware | select |  |  | 7489 | ja | – | – | both |
| `5.5832` | `backwash_trigger_input` | Rückspülung auslösen über Eingang | Start backwash via input | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5833` | `backwash_trigger_state` | Rückspülung auslösen, wenn Eingang | Start backwash, if input changes to | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5834` | `backwash_overflow_mode` | Beckenbetriebsart während Rückspülung | Desired mode during backwash | Firmware | select |  |  | 7492 | ja | – | – | both |
| `5.5835` | `backwash_btc_level_active` | Rückspülung bei hohem Behälter-Füllstand | Backwash at high water levels in the tank | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5836` | `backwash_buttons_2` | Betriebsart Rückspülung | Mode of Operation backwash | Firmware | select |  |  | 7407 | ja | – | – | both |
| `5.5837` | `backwash_buttons_3` | Betriebsart (1: Manuelles Rückspülen) | Mode of Operation (1: Manual backwash) | Firmware | select |  |  | 7407 | ja | – | – | both |
| `5.5838` | `backwash_output_overflow` | Schaltfunktion für Rinnenbetrieb | Switching function for overflow mode | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5839` | `btc_switch_to_overflow` | Zwangs-Rinnenbetrieb im Überlaufschutz | Force overflow mode in overflow prot. | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5840` | `backwash_output_floor_drain` | Schaltfunktion für Bodenablauf | Switching function for floor drain | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5841` | `backwash_state_floor_drain` | Schaltzustand für Bodenablauf | Switching state for floor drain | Firmware | switch |  |  | 7001 | ja | – | – | both |
| `5.5842` | `backwash_fill_before_backwash` | Behälter vor Rückspülung füllen | Fill tank before backwash | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5843` | `pump_t_antifreeze_input` | Temperatur-Eingang für Frostschutz | Temperature input for frost protection | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5844` | `pump_antifreeze_speed` | Betriebsart für Frostschutz | Pump speed for frost protection | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5845` | `in1_mail_if_on` | Meldung bei Wechsel AUS => EIN (in1 mail if on) | Message on change OFF => ON (in1 mail if on) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5846` | `in1_mail_if_off` | Meldung bei Wechsel EIN => AUS (in1 mail if off) | Message on change ON => OFF (in1 mail if off) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5847` | `in2_mail_if_on` | Meldung bei Wechsel AUS => EIN (in2 mail if on) | Message on change OFF => ON (in2 mail if on) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5848` | `in2_mail_if_off` | Meldung bei Wechsel EIN => AUS (in2 mail if off) | Message on change ON => OFF (in2 mail if off) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5849` | `in3_mail_if_on` | Meldung bei Wechsel AUS => EIN (in3 mail if on) | Message on change OFF => ON (in3 mail if on) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5850` | `in3_mail_if_off` | Meldung bei Wechsel EIN => AUS (in3 mail if off) | Message on change ON => OFF (in3 mail if off) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5851` | `in4_mail_if_on` | Meldung bei Wechsel AUS => EIN (in4 mail if on) | Message on change OFF => ON (in4 mail if on) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5852` | `in4_mail_if_off` | Meldung bei Wechsel EIN => AUS (in4 mail if off) | Message on change ON => OFF (in4 mail if off) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5853` | `in1_block_dosing` | Dosierung blockieren durch Eingang (in1 block dosing) | Block dosing depending on input (in1 block dosing) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5854` | `in1_block_dosing_state` | Dosierung blockieren wenn Eingang... (in1 block dosing state) | Block dosing if input is (in1 block dosing state) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5855` | `in2_block_dosing` | Dosierung blockieren durch Eingang (in2 block dosing) | Block dosing depending on input (in2 block dosing) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5856` | `in2_block_dosing_state` | Dosierung blockieren wenn Eingang... (in2 block dosing state) | Block dosing if input is (in2 block dosing state) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5857` | `in3_block_dosing` | Dosierung blockieren durch Eingang (in3 block dosing) | Block dosing depending on input (in3 block dosing) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5858` | `in3_block_dosing_state` | Dosierung blockieren wenn Eingang... (in3 block dosing state) | Block dosing if input is (in3 block dosing state) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5859` | `in4_block_dosing` | Dosierung blockieren durch Eingang (in4 block dosing) | Block dosing depending on input (in4 block dosing) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5860` | `in4_block_dosing_state` | Dosierung blockieren wenn Eingang... (in4 block dosing state) | Block dosing if input is (in4 block dosing state) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5861` | `out1_p1_t_input` | Temperatureingang für Messwert (Ausgang 1) [5.5861] | Temperature input for measurement (Output 1) [5.5861] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5862` | `out1_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 1) [5.5862] | Fixed limit or other reading as limit (Output 1) [5.5862] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5863` | `out1_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 1) [5.5863] | Temperature input for limit (Output 1) [5.5863] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5864` | `out1_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 1) [5.5864] | Reading < limit (Output 1) [5.5864] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5865` | `out1_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 1) [5.5865] | Reading ≥ limit (Output 1) [5.5865] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5866` | `out1_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 1) [5.5866] | Linked switching function (Output 1) [5.5866] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5867` | `out1_p1_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 1) [5.5867] | Linked function ON => (Output 1) [5.5867] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5868` | `out1_p1_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 1) [5.5868] | Linked function OFF => (Output 1) [5.5868] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5869` | `out1_p2_t_input` | Temperatureingang für Messwert (Ausgang 1) [5.5869] | Temperature input for measurement (Output 1) [5.5869] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5870` | `out1_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 1) [5.5870] | Fixed limit or other reading as limit (Output 1) [5.5870] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5871` | `out1_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 1) [5.5871] | Temperature input for limit (Output 1) [5.5871] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5872` | `out1_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 1) [5.5872] | Reading < limit (Output 1) [5.5872] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5873` | `out1_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 1) [5.5873] | Reading ≥ limit (Output 1) [5.5873] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5874` | `out1_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 1) [5.5874] | Linked switching function (Output 1) [5.5874] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5875` | `out1_p2_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 1) [5.5875] | Linked function ON => (Output 1) [5.5875] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5876` | `out1_p2_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 1) [5.5876] | Linked function OFF => (Output 1) [5.5876] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5877` | `out1_p3_t_input` | Temperatureingang für Messwert (Ausgang 1) [5.5877] | Temperature input for measurement (Output 1) [5.5877] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5878` | `out1_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 1) [5.5878] | Fixed limit or other reading as limit (Output 1) [5.5878] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5879` | `out1_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 1) [5.5879] | Temperature input for limit (Output 1) [5.5879] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5880` | `out1_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 1) [5.5880] | Reading < limit (Output 1) [5.5880] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5881` | `out1_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 1) [5.5881] | Reading ≥ limit (Output 1) [5.5881] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5882` | `out1_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 1) [5.5882] | Linked switching function (Output 1) [5.5882] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5883` | `out1_p3_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 1) [5.5883] | Linked function ON => (Output 1) [5.5883] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5884` | `out1_p3_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 1) [5.5884] | Linked function OFF => (Output 1) [5.5884] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5885` | `out2_p1_t_input` | Temperatureingang für Messwert (Ausgang 2) [5.5885] | Temperature input for measurement (Output 2) [5.5885] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5886` | `out2_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 2) [5.5886] | Fixed limit or other reading as limit (Output 2) [5.5886] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5887` | `out2_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 2) [5.5887] | Temperature input for limit (Output 2) [5.5887] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5888` | `out2_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 2) [5.5888] | Reading < limit (Output 2) [5.5888] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5889` | `out2_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 2) [5.5889] | Reading ≥ limit (Output 2) [5.5889] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5890` | `out2_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 2) [5.5890] | Linked switching function (Output 2) [5.5890] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5891` | `out2_p1_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 2) [5.5891] | Linked function ON => (Output 2) [5.5891] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5892` | `out2_p1_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 2) [5.5892] | Linked function OFF => (Output 2) [5.5892] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5893` | `out2_p2_t_input` | Temperatureingang für Messwert (Ausgang 2) [5.5893] | Temperature input for measurement (Output 2) [5.5893] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5894` | `out2_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 2) [5.5894] | Fixed limit or other reading as limit (Output 2) [5.5894] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5895` | `out2_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 2) [5.5895] | Temperature input for limit (Output 2) [5.5895] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5896` | `out2_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 2) [5.5896] | Reading < limit (Output 2) [5.5896] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5897` | `out2_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 2) [5.5897] | Reading ≥ limit (Output 2) [5.5897] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5898` | `out2_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 2) [5.5898] | Linked switching function (Output 2) [5.5898] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5899` | `out2_p2_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 2) [5.5899] | Linked function ON => (Output 2) [5.5899] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5900` | `out2_p2_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 2) [5.5900] | Linked function OFF => (Output 2) [5.5900] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5901` | `out2_p3_t_input` | Temperatureingang für Messwert (Ausgang 2) [5.5901] | Temperature input for measurement (Output 2) [5.5901] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5902` | `out2_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 2) [5.5902] | Fixed limit or other reading as limit (Output 2) [5.5902] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5903` | `out2_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 2) [5.5903] | Temperature input for limit (Output 2) [5.5903] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5904` | `out2_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 2) [5.5904] | Reading < limit (Output 2) [5.5904] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5905` | `out2_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 2) [5.5905] | Reading ≥ limit (Output 2) [5.5905] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5906` | `out2_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 2) [5.5906] | Linked switching function (Output 2) [5.5906] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5907` | `out2_p3_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 2) [5.5907] | Linked function ON => (Output 2) [5.5907] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5908` | `out2_p3_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 2) [5.5908] | Linked function OFF => (Output 2) [5.5908] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5909` | `out2_p2_type` | Programm-Typ (Ausgang 2) [5.5909] | Type of program (Output 2) [5.5909] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5910` | `out2_p2_input` | Verwendeter Schalt-Eingang (Ausgang 2) [5.5910] | Used switch input (Output 2) [5.5910] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5911` | `out2_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 2) [5.5911] | External switch on (Output 2) [5.5911] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5912` | `out2_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 2) [5.5912] | External switch off (Output 2) [5.5912] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5913` | `out2_p2_button` | Funktion des externen Tasters (Ausgang 2) [5.5913] | External push button function (Output 2) [5.5913] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5914` | `out2_p2_output` | Anderer Ausgang (Ausgang 2) [5.5914] | Other Output (Output 2) [5.5914] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5915` | `out2_p2_other_output_on` | Anderer Ausgang EIN => (Ausgang 2) [5.5915] | Other output ON => (Output 2) [5.5915] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5916` | `out2_p2_other_output_off` | Anderer Ausgang AUS => (Ausgang 2) [5.5916] | Other output OFF => (Output 2) [5.5916] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5917` | `out2_p3_type` | Programm-Typ (Ausgang 2) [5.5917] | Type of program (Output 2) [5.5917] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5918` | `out2_p3_input` | Verwendeter Schalt-Eingang (Ausgang 2) [5.5918] | Used switch input (Output 2) [5.5918] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5919` | `out2_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 2) [5.5919] | External switch on (Output 2) [5.5919] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5920` | `out2_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 2) [5.5920] | External switch off (Output 2) [5.5920] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5921` | `out2_p3_button` | Funktion des externen Tasters (Ausgang 2) [5.5921] | External push button function (Output 2) [5.5921] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5922` | `out2_p3_output` | Anderer Ausgang (Ausgang 2) [5.5922] | Other Output (Output 2) [5.5922] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5923` | `out2_p3_other_output_on` | Anderer Ausgang EIN => (Ausgang 2) [5.5923] | Other output ON => (Output 2) [5.5923] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5924` | `out2_p3_other_output_off` | Anderer Ausgang AUS => (Ausgang 2) [5.5924] | Other output OFF => (Output 2) [5.5924] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5925` | `out1_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 1) | Block dosing depending on output (Output 1) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5926` | `out1_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 1) | Block dosing if output is... (Output 1) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5927` | `out2_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 2) | Block dosing depending on output (Output 2) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5928` | `out2_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 2) | Block dosing if output is... (Output 2) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.5929` | `flow_alarm_pump_active` | Abhängigkeit von der Filterpumpe | Use flow dependency on filter pump | Firmware | switch |  |  | 7006 | ja | – | – | both |
| `5.5930` | `flow_alarm_pump_off` | Flow-Alarm wenn Filterpumpe AUS | Flow alarm if filter pump OFF | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.5931` | `flow_alarm_pump_eco` | Flow-Alarm wenn Filterpumpe ECO | Flow alarm if filter pump ECO | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5932` | `flow_alarm_pump_normal` | Flow-Alarm wenn Filterpumpe NORMAL | Flow alarm if filter pump NORMAL | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5933` | `flow_alarm_pump_high` | Flow-Alarm wenn Filterpumpe ERHÖHT | Flow alarm if filter pump HIGH | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.5934` | `in1_msg` | Meldung auslösen… (in1 msg) | Trigger a message… (in1 msg) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5935` | `in2_msg` | Meldung auslösen… (in2 msg) | Trigger a message… (in2 msg) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5936` | `in3_msg` | Meldung auslösen… (in3 msg) | Trigger a message… (in3 msg) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5937` | `in4_msg` | Meldung auslösen… (in4 msg) | Trigger a message… (in4 msg) | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5938` | `compressor_output` | Relais-Ausgang Kompressor (optional) | Relay output compressor (optional) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5939` | `empty_pool_output` | Relais-Ausgang Pool Entleeren (optional) | Relay output to empty pool (optional) | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5940` | `overheating_pump_mode` | Betriebsart der Filterpumpe (overheating pump mode) | Filter pump mode (overheating pump mode) | Firmware | select |  |  | 7240 | ja | – | – | both |
| `5.5941` | `out10_p1_t_input` | Temperatureingang für Messwert (Ausgang 10) [5.5941] | Temperature input for measurement (Output 10) [5.5941] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5942` | `out10_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5942] | Fixed limit or other reading as limit (Output 10) [5.5942] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5943` | `out10_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 10) [5.5943] | Temperature input for limit (Output 10) [5.5943] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5944` | `out10_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 10) [5.5944] | Reading < limit (Output 10) [5.5944] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5945` | `out10_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 10) [5.5945] | Reading ≥ limit (Output 10) [5.5945] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5946` | `out10_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5946] | Linked switching function (Output 10) [5.5946] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5947` | `out10_p1_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5947] | Linked function ON => (Output 10) [5.5947] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5948` | `out10_p1_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5948] | Linked function OFF => (Output 10) [5.5948] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5949` | `out10_p2_type` | Programm-Typ (Ausgang 10) [5.5949] | Type of program (Output 10) [5.5949] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5950` | `out10_p2_input` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5950] | Used switch input (Output 10) [5.5950] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5951` | `out10_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 10) [5.5951] | External switch on (Output 10) [5.5951] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5952` | `out10_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 10) [5.5952] | External switch off (Output 10) [5.5952] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5953` | `out10_p2_button` | Funktion des externen Tasters (Ausgang 10) [5.5953] | External push button function (Output 10) [5.5953] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5954` | `out10_p2_output` | Anderer Ausgang (Ausgang 10) [5.5954] | Other Output (Output 10) [5.5954] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5955` | `out10_p2_other_output_on` | Anderer Ausgang EIN => (Ausgang 10) [5.5955] | Other output ON => (Output 10) [5.5955] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5956` | `out10_p2_other_output_off` | Anderer Ausgang AUS => (Ausgang 10) [5.5956] | Other output OFF => (Output 10) [5.5956] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5957` | `out10_p2_t_input` | Temperatureingang für Messwert (Ausgang 10) [5.5957] | Temperature input for measurement (Output 10) [5.5957] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5958` | `out10_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5958] | Fixed limit or other reading as limit (Output 10) [5.5958] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5959` | `out10_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 10) [5.5959] | Temperature input for limit (Output 10) [5.5959] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5960` | `out10_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 10) [5.5960] | Reading < limit (Output 10) [5.5960] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5961` | `out10_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 10) [5.5961] | Reading ≥ limit (Output 10) [5.5961] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5962` | `out10_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5962] | Linked switching function (Output 10) [5.5962] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5963` | `out10_p2_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5963] | Linked function ON => (Output 10) [5.5963] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5964` | `out10_p2_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5964] | Linked function OFF => (Output 10) [5.5964] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5965` | `out10_p3_type` | Programm-Typ (Ausgang 10) [5.5965] | Type of program (Output 10) [5.5965] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5966` | `out10_p3_input` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5966] | Used switch input (Output 10) [5.5966] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5967` | `out10_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 10) [5.5967] | External switch on (Output 10) [5.5967] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5968` | `out10_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 10) [5.5968] | External switch off (Output 10) [5.5968] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5969` | `out10_p3_button` | Funktion des externen Tasters (Ausgang 10) [5.5969] | External push button function (Output 10) [5.5969] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5970` | `out10_p3_output` | Anderer Ausgang (Ausgang 10) [5.5970] | Other Output (Output 10) [5.5970] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5971` | `out10_p3_other_output_on` | Anderer Ausgang EIN => (Ausgang 10) [5.5971] | Other output ON => (Output 10) [5.5971] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5972` | `out10_p3_other_output_off` | Anderer Ausgang AUS => (Ausgang 10) [5.5972] | Other output OFF => (Output 10) [5.5972] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5973` | `out10_p3_t_input` | Temperatureingang für Messwert (Ausgang 10) [5.5973] | Temperature input for measurement (Output 10) [5.5973] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5974` | `out10_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5974] | Fixed limit or other reading as limit (Output 10) [5.5974] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5975` | `out10_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 10) [5.5975] | Temperature input for limit (Output 10) [5.5975] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5976` | `out10_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 10) [5.5976] | Reading < limit (Output 10) [5.5976] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5977` | `out10_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 10) [5.5977] | Reading ≥ limit (Output 10) [5.5977] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5978` | `out10_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5978] | Linked switching function (Output 10) [5.5978] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5979` | `out10_p3_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5979] | Linked function ON => (Output 10) [5.5979] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5980` | `out10_p3_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5980] | Linked function OFF => (Output 10) [5.5980] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5981` | `out10_p4_type` | Programm-Typ (Ausgang 10) [5.5981] | Type of program (Output 10) [5.5981] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5982` | `out10_p4_input` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5982] | Used switch input (Output 10) [5.5982] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.5983` | `out10_p4_action_if_cond_true` | Externer Schalter ein (Ausgang 10) [5.5983] | External switch on (Output 10) [5.5983] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5984` | `out10_p4_action_if_cond_false` | Externer Schalter aus (Ausgang 10) [5.5984] | External switch off (Output 10) [5.5984] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5985` | `out10_p4_button` | Funktion des externen Tasters (Ausgang 10) [5.5985] | External push button function (Output 10) [5.5985] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.5986` | `out10_p4_output` | Anderer Ausgang (Ausgang 10) [5.5986] | Other Output (Output 10) [5.5986] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.5987` | `out10_p4_other_output_on` | Anderer Ausgang EIN => (Ausgang 10) [5.5987] | Other output ON => (Output 10) [5.5987] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5988` | `out10_p4_other_output_off` | Anderer Ausgang AUS => (Ausgang 10) [5.5988] | Other output OFF => (Output 10) [5.5988] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5989` | `out10_p4_t_input` | Temperatureingang für Messwert (Ausgang 10) [5.5989] | Temperature input for measurement (Output 10) [5.5989] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5990` | `out10_p4_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5990] | Fixed limit or other reading as limit (Output 10) [5.5990] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.5991` | `out10_p4_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 10) [5.5991] | Temperature input for limit (Output 10) [5.5991] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5992` | `out10_p4_t_below_limit` | Messwert < Grenzwert (Ausgang 10) [5.5992] | Reading < limit (Output 10) [5.5992] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5993` | `out10_p4_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 10) [5.5993] | Reading ≥ limit (Output 10) [5.5993] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5994` | `out10_p4_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5994] | Linked switching function (Output 10) [5.5994] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.5995` | `out10_p4_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5995] | Linked function ON => (Output 10) [5.5995] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.5996` | `out10_p4_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5996] | Linked function OFF => (Output 10) [5.5996] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.6001` | `controller_type_gal` | Geräte-Typ (Konfig-Modul) | Device Type (Configuration module) | Firmware | sensor |  |  | 7368 | – | – | – | both |
| `5.6002` | `type_current_var` | Aktuelle Pflegemethode (type current var) | Current Care Method | Firmware | sensor |  |  | 7131 | – | – | – | both |
| `5.6003` | `flow_bnc` | Flow-Eingang IN 1 [6] / BNC | Flow Input IN 1 [6 ] / BNC | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6004` | `ph_op_status` | Betriebszustand pH | Operation Status pH | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6005` | `cl_op_status` | Betriebszustand Chlor | Operation Status Chlorine | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6006` | `mv_op_status` | Betriebszustand Redox (mV) | Operation Status Redox (mV) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6007` | `o2_op_status` | Betriebszustand O2 (BayroSoft) | Operation Status O2 (BayroSoft) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6008` | `ph_current_dos_dir` | Dosierrichtung pH (ph current dos dir) | Dosing direction | Firmware | sensor |  |  | 7119 | – | – | – | both |
| `5.6009` | `cl_current_dos_dir` | Dosierrichtung Chlor (cl current dos dir) | Dosing direction chlorine | Firmware | sensor |  |  | 7118 | – | – | – | both |
| `5.6010` | `mv_current_dos_dir` | Dosierrichtung Redox (mV) | Dosing direction Redox (mV) | Firmware | sensor |  |  | 7118 | – | – | – | both |
| `5.6011` | `o2_current_dos_dir` | Dosierrichtung O2 (BayroSoft) | Dosing direction O2 (BayroSoft) | Firmware | sensor |  |  | 7121 | – | – | – | both |
| `5.6012` | `ph_pump_on` | Pumpe pH | Pump pH | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6013` | `cl_pump_on` | Pumpe Chlor | Pump Chlorine | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6014` | `br_pump_on` | Pumpe Brom | Pump Bromine | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6015` | `mv_pump_on` | Pumpe Redox (mV) | Pump Redox (mV) | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6016` | `o2_pump_on` | Pumpe O2 (BayroSoft) | Pump O2 (BayroSoft) | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6017` | `level_disinf` | Niveau Desinfektion [BNC] | Level Disinfection [BNC] | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6018` | `level_ph` | Niveau pH [BNC] | Level pH [BNC] | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6019` | `flow_omron` | Flow-Eingang (OMRON) | Flow Input (OMRON) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6020` | `in0` | Eingang IN 1 [6] | Input IN 1 [6] | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6021` | `in1` | Eingang IN 2 [7] | Input IN 2 [7] | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6022` | `in2` | Eingang IN 3 [8] | Input IN 3 [8] | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6023` | `in3` | Eingang IN 4 [9] | Input IN 4 [9] | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6024` | `day_of_week` | Wochentag | Day of the Week | Firmware | sensor |  |  | 7022 | – | – | – | both |
| `5.6025` | `t_op_status` | Heizung (t op status) | Heating (t op status) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6026` | `t_dos_status` | Heizung (t dos status) | Heating (t dos status) | Firmware | sensor |  |  | 7006 | – | – | – | both |
| `5.6027` | `heating_on_off` | Heizen | Heating (heating on off) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6028` | `out1_on_off` | Ausgang 1 Schaltzustand | Output 1 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6029` | `out2_on_off` | Ausgang 2 Schaltzustand | Output 2 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6030` | `out3_on_off` | Ausgang 3 Schaltzustand | Output 3 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6031` | `out4_on_off` | Ausgang 4 Schaltzustand | Output 4 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6032` | `ph_on_off` | pH (ph on off) | pH (ph on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6033` | `cl_on_off` | Cl (cl on off) | Cl (cl on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6034` | `br_on_off` | Br (br on off) | Br (br on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6035` | `mv_on_off` | mV (mv on off) | mV (mv on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6036` | `o2_on_off` | O2 (o2 on off) | O2 (o2 on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6037` | `pump_on_off` | Filterpumpe (pump on off) | Filterpumpe | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6038` | `flock_on_off` | Flockmatic (flock on off) | Flockmatic (flock on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6039` | `t_on` | Heizung | Heating | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6040` | `solar_on` | Solarheizung | Solar heating | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6041` | `salt_on_off` | Salz-Elektrolyse (salt on off) | Salz-Elektrolyse | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6042` | `eco_on_off` | Eco-Betrieb (eco on off) | Eco-Betrieb | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6043` | `master_on_off` | Master on/off (master on off) | Master on/off (master on off) | Firmware | sensor |  |  | 7001 | – | – | – | both |
| `5.6044` | `config_module` | Konfig-Modul | Config Module | Firmware | sensor |  |  | 7123 | – | – | – | both |
| `5.6045` | `solar_op_status` | Solar (solar op status) | Solar (solar op status) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6046` | `solar_dos_status` | Solar (solar dos status) | Solar (solar dos status) | Firmware | sensor |  |  | 7006 | – | – | – | both |
| `5.6047` | `solar_on_off` | Solar (solar on off) | Solar (solar on off) | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6048` | `br_op_status` | Betriebszustand Brom | Operation Status bromine | Firmware | sensor |  |  | 7002 | – | – | – | both |
| `5.6049` | `br_current_dos_dir` | Dosierrichtung Brom (br current dos dir) | Dosing direction bromine | Firmware | sensor |  |  | 7118 | – | – | – | both |
| `5.6050` | `webportal_status_ph` | Portalstatus pH | Portal status pH | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6051` | `webportal_status_cl` | Portalstatus Chlor | Portal status Chlorine | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6052` | `webportal_status_br` | Portalstatus Brom | Portal status Bromine | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6053` | `webportal_status_mv` | Portalstatus Redox | Portal status Redox | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6054` | `webportal_status_t1` | Portalstatus Temperatur 1 | Portal status Temperature 1 | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6055` | `webportal_status_o2` | Portalstatus Sauerstoff | Portal status Oxygen | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6056` | `webportal_status_global` | Portalstatus gesamt | Portal status overall | abgeleitet | sensor |  |  | 7436 | – | – | – | both |
| `5.6057` | `webportal_connection_status` | Verbindungs-Status | Connection status | Firmware | sensor |  |  | 7454 | – | – | – | both |
| `5.6058` | `out5_on_off` | Ausgang 5 Schaltzustand | Output 5 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6059` | `out6_on_off` | Ausgang 6 Schaltzustand | Output 6 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6060` | `out7_on_off` | Ausgang 7 Schaltzustand | Output 7 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6061` | `out8_on_off` | Ausgang 8 Schaltzustand | Output 8 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6062` | `out9_on_off` | Ausgang 9 Schaltzustand | Output 9 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6063` | `out10_on_off` | Ausgang 10 Schaltzustand | Output 10 state | Firmware | sensor |  |  | 7001 | – | ja | ja | both |
| `5.6064` | `ph_canister_level` | pH Kanister | pH canister | Firmware | sensor |  |  | 7521 | – | ja | ja | both |
| `5.6065` | `ph_status` | pH Status | pH status | Firmware | sensor |  |  | 7524 | – | ja | ja | both |
| `5.6066` | `cl_canister_level` | Chlor Kanister | Chlorine canister | Firmware | sensor |  |  | 7521 | – | ja | ja | both |
| `5.6067` | `cl_status` | Chlor Status | Chlorine status | Firmware | sensor |  |  | 7524 | – | ja | ja | both |
| `5.6068` | `mv_canister_level` | Chlor Kanister (Redox) | Chlorine canister (redox) | Firmware | sensor |  |  | 7521 | – | ja | ja | both |
| `5.6069` | `mv_status` | Redox Status | Redox status | Firmware | sensor |  |  | 7524 | – | ja | ja | both |
| `5.6070` | `o2_canister_level` | O2 Kanister | O2 canister | Firmware | sensor |  |  | 7521 | – | ja | ja | both |
| `5.6071` | `o2_status` | O2 Status | O2 status | Firmware | sensor |  |  | 7524 | – | ja | ja | both |
| `5.6072` | `br_status` | Brom Status | Bromine status | Firmware | sensor |  |  | 7524 | – | ja | ja | both |
| `5.6073` | `out1_status` | Status of function OUT1 (Universal 1) | Status of function OUT1 (Universal 1) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6074` | `out2_status` | Status of function OUT2 (Universal 2) | Status of function OUT2 (Universal 2) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6075` | `out3_status` | Status of function OUT3 (Universal 3) | Status of function OUT3 (Universal 3) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6076` | `out4_status` | Status of function OUT4 (Universal 4) | Status of function OUT4 (Universal 4) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6077` | `out5_status` | Status of function OUT5 (Universal 5) | Status of function OUT5 (Universal 5) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6078` | `out6_status` | Status of function OUT6 (Universal 6) | Status of function OUT6 (Universal 6) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6079` | `out7_status` | Status of function OUT7 (Universal 7) | Status of function OUT7 (Universal 7) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6080` | `out8_status` | Status of function OUT8 (Universal 8) | Status of function OUT8 (Universal 8) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6081` | `out9_status` | Status of function OUT9 (Universal 9) | Status of function OUT9 (Universal 9) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6082` | `out10_status` | Status of function OUT10 (Universal 10) | Status of function OUT10 (Universal 10) | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6083` | `pump_current_speed` | Filterpumpe aktuelle Drehzahl | Filter pump current speed | Firmware | sensor |  |  | 7239 | – | ja | ja | both |
| `5.6084` | `pump_available_speeds` | Filterpumpe verfügbare Drehzahlen | Filter pump available speeds | Firmware | sensor |  |  | 7240 | – | ja | ja | both |
| `5.6085` | `btc_status` | Schwallwasserbehälter Status | Balance tank status | Firmware | sensor |  |  | 7524 | – | ja | ja | both |
| `5.6086` | `btc_current_mode` | Schwallwasserbehälter Betriebsart | Balance tank mode | Firmware | sensor |  |  | 7528 | – | ja | ja | both |
| `5.6087` | `whirlpool_status` | Status of the Whirlpool module | Status of the Whirlpool module | Firmware | sensor |  |  | 7524 | – | – | – | both |
| `5.6088` | `whirlpool_on_off` | Whirlpool | Whirlpool | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6089` | `whirlpool_heating_on_off` | Whirlpool Heizung | Whirlpool heating | Firmware | sensor |  |  | 7002 | – | ja | ja | both |
| `5.6090` | `ph_available` | pH vorhanden | pH available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6091` | `cl_available` | Chlor vorhanden | Chlorine available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6092` | `br_available` | Brom vorhanden | Bromine available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6093` | `mv_measure_available` | Redoxmessung vorhanden | Redox measurement available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6094` | `mv_dosing_cl_available` | Chlordosierung über Redox vorhanden | Chlorine dosing via Redox available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6095` | `o2_available` | Sauerstoff vorhanden | Oxygen available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6096` | `t1_available` | Temperatur 1 vorhanden | Temperature 1 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6097` | `t2_available` | Temperatur 2 vorhanden | Temperature 2 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6098` | `t3_available` | Temperatur 3 vorhanden | Temperature 3 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6099` | `heating_available` | Heizung vorhanden | Heating available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6100` | `solar_available` | Solar vorhanden | Solar available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6101` | `pump_available` | Pumpe vorhanden | Pump available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6102` | `btc_available` | BTC vorhanden | BTC available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6103` | `backwash_available` | Rückspülung vorhanden | Backwash available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6104` | `out1_available` | Ausgang 1 vorhanden | Output 1 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6105` | `out2_available` | Ausgang 2 vorhanden | Output 2 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6106` | `out3_available` | Ausgang 3 vorhanden | Output 3 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6107` | `out4_available` | Ausgang 4 vorhanden | Output 4 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6108` | `out5_available` | Ausgang 5 vorhanden | Output 5 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6109` | `out6_available` | Ausgang 6 vorhanden | Output 6 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6110` | `out7_available` | Ausgang 7 vorhanden | Output 7 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6111` | `out8_available` | Ausgang 8 vorhanden | Output 8 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6112` | `out9_available` | Ausgang 9 vorhanden | Output 9 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6113` | `out10_available` | Ausgang 10 vorhanden | Output 10 available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6114` | `whirlpool_available` | Whirlpool vorhanden | Whirlpool available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6115` | `pv_available` | Pv vorhanden | Pv available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6116` | `flock_available` | Flockmittel vorhanden | Flocculant available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6117` | `mv_dosing_br_available` | Mv dosing br vorhanden | Mv dosing br available | abgeleitet | sensor |  |  | 7003 | – | ja | ja | both |
| `5.6118` | `mqtt_connection_status` | Verbindungs-Status MQTT (für App) | Connection status MQTT (for App) | Firmware | sensor |  |  | 7534 | – | – | – | both |
| `5.21999` | `out10_p5_type` | Programm-Typ (Ausgang 10) [5.21999] | Type of program (Output 10) [5.21999] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22000` | `out10_p5_input` | Verwendeter Schalt-Eingang (Ausgang 10) [5.22000] | Used switch input (Output 10) [5.22000] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22001` | `out10_p5_action_if_cond_true` | Externer Schalter ein (Ausgang 10) [5.22001] | External switch on (Output 10) [5.22001] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22002` | `out10_p5_action_if_cond_false` | Externer Schalter aus (Ausgang 10) [5.22002] | External switch off (Output 10) [5.22002] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22003` | `out10_p5_button` | Funktion des externen Tasters (Ausgang 10) [5.22003] | External push button function (Output 10) [5.22003] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22004` | `out10_p5_output` | Anderer Ausgang (Ausgang 10) [5.22004] | Other Output (Output 10) [5.22004] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22005` | `out10_p5_other_output_on` | Anderer Ausgang EIN => (Ausgang 10) [5.22005] | Other output ON => (Output 10) [5.22005] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22006` | `out10_p5_other_output_off` | Anderer Ausgang AUS => (Ausgang 10) [5.22006] | Other output OFF => (Output 10) [5.22006] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22007` | `out10_p5_t_input` | Temperatureingang für Messwert (Ausgang 10) [5.22007] | Temperature input for measurement (Output 10) [5.22007] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22008` | `out10_p5_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.22008] | Fixed limit or other reading as limit (Output 10) [5.22008] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22009` | `out10_p5_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 10) [5.22009] | Temperature input for limit (Output 10) [5.22009] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22010` | `out10_p5_t_below_limit` | Messwert < Grenzwert (Ausgang 10) [5.22010] | Reading < limit (Output 10) [5.22010] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22011` | `out10_p5_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 10) [5.22011] | Reading ≥ limit (Output 10) [5.22011] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22012` | `out10_p5_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 10) [5.22012] | Linked switching function (Output 10) [5.22012] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22013` | `out10_p5_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 10) [5.22013] | Linked function ON => (Output 10) [5.22013] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22014` | `out10_p5_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 10) [5.22014] | Linked function OFF => (Output 10) [5.22014] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22015` | `out10_p6_type` | Programm-Typ (Ausgang 10) [5.22015] | Type of program (Output 10) [5.22015] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22016` | `out10_p6_input` | Verwendeter Schalt-Eingang (Ausgang 10) [5.22016] | Used switch input (Output 10) [5.22016] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22017` | `out10_p6_action_if_cond_true` | Externer Schalter ein (Ausgang 10) [5.22017] | External switch on (Output 10) [5.22017] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22018` | `out10_p6_action_if_cond_false` | Externer Schalter aus (Ausgang 10) [5.22018] | External switch off (Output 10) [5.22018] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22019` | `out10_p6_button` | Funktion des externen Tasters (Ausgang 10) [5.22019] | External push button function (Output 10) [5.22019] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22020` | `out10_p6_output` | Anderer Ausgang (Ausgang 10) [5.22020] | Other Output (Output 10) [5.22020] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22021` | `out10_p6_other_output_on` | Anderer Ausgang EIN => (Ausgang 10) [5.22021] | Other output ON => (Output 10) [5.22021] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22022` | `out10_p6_other_output_off` | Anderer Ausgang AUS => (Ausgang 10) [5.22022] | Other output OFF => (Output 10) [5.22022] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22023` | `out10_p6_t_input` | Temperatureingang für Messwert (Ausgang 10) [5.22023] | Temperature input for measurement (Output 10) [5.22023] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22024` | `out10_p6_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.22024] | Fixed limit or other reading as limit (Output 10) [5.22024] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22025` | `out10_p6_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 10) [5.22025] | Temperature input for limit (Output 10) [5.22025] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22026` | `out10_p6_t_below_limit` | Messwert < Grenzwert (Ausgang 10) [5.22026] | Reading < limit (Output 10) [5.22026] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22027` | `out10_p6_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 10) [5.22027] | Reading ≥ limit (Output 10) [5.22027] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22028` | `out10_p6_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 10) [5.22028] | Linked switching function (Output 10) [5.22028] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22029` | `out10_p6_linked_output_on` | Verknüpfte Funktion EIN => (Ausgang 10) [5.22029] | Linked function ON => (Output 10) [5.22029] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22030` | `out10_p6_linked_output_off` | Verknüpfte Funktion AUS => (Ausgang 10) [5.22030] | Linked function OFF => (Output 10) [5.22030] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22031` | `out10_function` | Schaltet "Universal 10" Rinne/Bodenablauf? | Universal 10 = Overflow/floor drain? | Firmware | select |  |  | 7494 | ja | – | – | both |
| `5.22032` | `btc_switch_to_floor_drain` | Öffne Bodenablauf im Trockenlaufschutz | Open floor drain in dry-run protection | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22033` | `first_backwash_done` | Erste Rückspülung ist erfolgt | First backwash done | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22034` | `last_backwash_was_unplanned` | Letzte Rückspülung war ungeplant | Last backwash was unplanned | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22035` | `timeout_1min_not_6h` | Zum Testen: Timeout 1 min statt 6 h | For testing: Timeout 6 h > 1 min | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22036` | `out3_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 3) | Block dosing depending on output (Output 3) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22037` | `out3_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 3) | Block dosing if output is... (Output 3) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22038` | `out4_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 4) | Block dosing depending on output (Output 4) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22039` | `out4_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 4) | Block dosing if output is... (Output 4) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22040` | `out5_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 5) | Block dosing depending on output (Output 5) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22041` | `out5_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 5) | Block dosing if output is... (Output 5) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22042` | `out7_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 7) | Block dosing depending on output (Output 7) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22043` | `out7_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 7) | Block dosing if output is... (Output 7) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22044` | `out8_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 8) | Block dosing depending on output (Output 8) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22045` | `out8_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 8) | Block dosing if output is... (Output 8) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22046` | `out9_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 9) | Block dosing depending on output (Output 9) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22047` | `out9_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 9) | Block dosing if output is... (Output 9) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22048` | `out10_block_dosing` | Dosierung blockieren durch Ausgang (Ausgang 10) | Block dosing depending on output (Output 10) | Firmware | switch |  |  | 7004 | ja | – | – | both |
| `5.22049` | `out10_block_dosing_state` | Dosierung blockieren wenn Ausgang... (Ausgang 10) | Block dosing if output is... (Output 10) | Firmware | select |  |  | 7001 | ja | – | – | both |
| `5.22050` | `out3_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 3) [5.22050] | Linked switching function (Output 3) [5.22050] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22051` | `out3_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 3) [5.22051] | Fixed limit or other reading as limit (Output 3) [5.22051] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22052` | `out3_p1_t_input` | Temperatureingang für Messwert (Ausgang 3) [5.22052] | Temperature input for measurement (Output 3) [5.22052] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22053` | `out3_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 3) [5.22053] | Temperature input for limit (Output 3) [5.22053] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22054` | `out3_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 3) [5.22054] | Reading < limit (Output 3) [5.22054] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22055` | `out3_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 3) [5.22055] | Reading ≥ limit (Output 3) [5.22055] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22056` | `out3_p2_type` | Programm-Typ (Ausgang 3) [5.22056] | Type of program (Output 3) [5.22056] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22057` | `out3_p2_input` | Verwendeter Schalt-Eingang (Ausgang 3) [5.22057] | Used switch input (Output 3) [5.22057] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22058` | `out3_p2_output` | Anderer Ausgang (Ausgang 3) [5.22058] | Other Output (Output 3) [5.22058] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22059` | `out3_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 3) [5.22059] | Linked switching function (Output 3) [5.22059] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22060` | `out3_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 3) [5.22060] | External switch on (Output 3) [5.22060] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22061` | `out3_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 3) [5.22061] | External switch off (Output 3) [5.22061] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22062` | `out3_p2_button` | Funktion des externen Tasters (Ausgang 3) [5.22062] | External push button function (Output 3) [5.22062] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22063` | `out3_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 3) [5.22063] | Fixed limit or other reading as limit (Output 3) [5.22063] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22064` | `out3_p2_t_input` | Temperatureingang für Messwert (Ausgang 3) [5.22064] | Temperature input for measurement (Output 3) [5.22064] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22065` | `out3_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 3) [5.22065] | Temperature input for limit (Output 3) [5.22065] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22066` | `out3_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 3) [5.22066] | Reading < limit (Output 3) [5.22066] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22067` | `out3_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 3) [5.22067] | Reading ≥ limit (Output 3) [5.22067] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22068` | `out3_p3_type` | Programm-Typ (Ausgang 3) [5.22068] | Type of program (Output 3) [5.22068] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22069` | `out3_p3_input` | Verwendeter Schalt-Eingang (Ausgang 3) [5.22069] | Used switch input (Output 3) [5.22069] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22070` | `out3_p3_output` | Anderer Ausgang (Ausgang 3) [5.22070] | Other Output (Output 3) [5.22070] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22071` | `out3_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 3) [5.22071] | Linked switching function (Output 3) [5.22071] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22072` | `out3_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 3) [5.22072] | External switch on (Output 3) [5.22072] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22073` | `out3_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 3) [5.22073] | External switch off (Output 3) [5.22073] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22074` | `out3_p3_button` | Funktion des externen Tasters (Ausgang 3) [5.22074] | External push button function (Output 3) [5.22074] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22075` | `out3_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 3) [5.22075] | Fixed limit or other reading as limit (Output 3) [5.22075] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22076` | `out3_p3_t_input` | Temperatureingang für Messwert (Ausgang 3) [5.22076] | Temperature input for measurement (Output 3) [5.22076] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22077` | `out3_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 3) [5.22077] | Temperature input for limit (Output 3) [5.22077] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22078` | `out3_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 3) [5.22078] | Reading < limit (Output 3) [5.22078] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22079` | `out3_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 3) [5.22079] | Reading ≥ limit (Output 3) [5.22079] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22080` | `out4_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 4) [5.22080] | Linked switching function (Output 4) [5.22080] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22081` | `out4_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 4) [5.22081] | Fixed limit or other reading as limit (Output 4) [5.22081] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22082` | `out4_p1_t_input` | Temperatureingang für Messwert (Ausgang 4) [5.22082] | Temperature input for measurement (Output 4) [5.22082] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22083` | `out4_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 4) [5.22083] | Temperature input for limit (Output 4) [5.22083] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22084` | `out4_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 4) [5.22084] | Reading < limit (Output 4) [5.22084] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22085` | `out4_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 4) [5.22085] | Reading ≥ limit (Output 4) [5.22085] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22086` | `out4_p2_type` | Programm-Typ (Ausgang 4) [5.22086] | Type of program (Output 4) [5.22086] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22087` | `out4_p2_input` | Verwendeter Schalt-Eingang (Ausgang 4) [5.22087] | Used switch input (Output 4) [5.22087] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22088` | `out4_p2_output` | Anderer Ausgang (Ausgang 4) [5.22088] | Other Output (Output 4) [5.22088] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22089` | `out4_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 4) [5.22089] | Linked switching function (Output 4) [5.22089] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22090` | `out4_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 4) [5.22090] | External switch on (Output 4) [5.22090] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22091` | `out4_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 4) [5.22091] | External switch off (Output 4) [5.22091] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22092` | `out4_p2_button` | Funktion des externen Tasters (Ausgang 4) [5.22092] | External push button function (Output 4) [5.22092] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22093` | `out4_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 4) [5.22093] | Fixed limit or other reading as limit (Output 4) [5.22093] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22094` | `out4_p2_t_input` | Temperatureingang für Messwert (Ausgang 4) [5.22094] | Temperature input for measurement (Output 4) [5.22094] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22095` | `out4_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 4) [5.22095] | Temperature input for limit (Output 4) [5.22095] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22096` | `out4_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 4) [5.22096] | Reading < limit (Output 4) [5.22096] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22097` | `out4_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 4) [5.22097] | Reading ≥ limit (Output 4) [5.22097] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22098` | `out4_p3_type` | Programm-Typ (Ausgang 4) [5.22098] | Type of program (Output 4) [5.22098] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22099` | `out4_p3_input` | Verwendeter Schalt-Eingang (Ausgang 4) [5.22099] | Used switch input (Output 4) [5.22099] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22100` | `out4_p3_output` | Anderer Ausgang (Ausgang 4) [5.22100] | Other Output (Output 4) [5.22100] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22101` | `out4_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 4) [5.22101] | Linked switching function (Output 4) [5.22101] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22102` | `out4_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 4) [5.22102] | External switch on (Output 4) [5.22102] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22103` | `out4_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 4) [5.22103] | External switch off (Output 4) [5.22103] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22104` | `out4_p3_button` | Funktion des externen Tasters (Ausgang 4) [5.22104] | External push button function (Output 4) [5.22104] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22105` | `out4_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 4) [5.22105] | Fixed limit or other reading as limit (Output 4) [5.22105] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22106` | `out4_p3_t_input` | Temperatureingang für Messwert (Ausgang 4) [5.22106] | Temperature input for measurement (Output 4) [5.22106] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22107` | `out4_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 4) [5.22107] | Temperature input for limit (Output 4) [5.22107] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22108` | `out4_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 4) [5.22108] | Reading < limit (Output 4) [5.22108] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22109` | `out4_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 4) [5.22109] | Reading ≥ limit (Output 4) [5.22109] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22110` | `out5_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 5) [5.22110] | Linked switching function (Output 5) [5.22110] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22111` | `out5_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 5) [5.22111] | Fixed limit or other reading as limit (Output 5) [5.22111] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22112` | `out5_p1_t_input` | Temperatureingang für Messwert (Ausgang 5) [5.22112] | Temperature input for measurement (Output 5) [5.22112] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22113` | `out5_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 5) [5.22113] | Temperature input for limit (Output 5) [5.22113] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22114` | `out5_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 5) [5.22114] | Reading < limit (Output 5) [5.22114] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22115` | `out5_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 5) [5.22115] | Reading ≥ limit (Output 5) [5.22115] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22116` | `out5_p2_type` | Programm-Typ (Ausgang 5) [5.22116] | Type of program (Output 5) [5.22116] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22117` | `out5_p2_input` | Verwendeter Schalt-Eingang (Ausgang 5) [5.22117] | Used switch input (Output 5) [5.22117] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22118` | `out5_p2_output` | Anderer Ausgang (Ausgang 5) [5.22118] | Other Output (Output 5) [5.22118] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22119` | `out5_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 5) [5.22119] | Linked switching function (Output 5) [5.22119] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22120` | `out5_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 5) [5.22120] | External switch on (Output 5) [5.22120] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22121` | `out5_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 5) [5.22121] | External switch off (Output 5) [5.22121] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22122` | `out5_p2_button` | Funktion des externen Tasters (Ausgang 5) [5.22122] | External push button function (Output 5) [5.22122] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22123` | `out5_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 5) [5.22123] | Fixed limit or other reading as limit (Output 5) [5.22123] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22124` | `out5_p2_t_input` | Temperatureingang für Messwert (Ausgang 5) [5.22124] | Temperature input for measurement (Output 5) [5.22124] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22125` | `out5_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 5) [5.22125] | Temperature input for limit (Output 5) [5.22125] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22126` | `out5_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 5) [5.22126] | Reading < limit (Output 5) [5.22126] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22127` | `out5_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 5) [5.22127] | Reading ≥ limit (Output 5) [5.22127] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22128` | `out5_p3_type` | Programm-Typ (Ausgang 5) [5.22128] | Type of program (Output 5) [5.22128] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22129` | `out5_p3_input` | Verwendeter Schalt-Eingang (Ausgang 5) [5.22129] | Used switch input (Output 5) [5.22129] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22130` | `out5_p3_output` | Anderer Ausgang (Ausgang 5) [5.22130] | Other Output (Output 5) [5.22130] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22131` | `out5_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 5) [5.22131] | Linked switching function (Output 5) [5.22131] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22132` | `out5_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 5) [5.22132] | External switch on (Output 5) [5.22132] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22133` | `out5_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 5) [5.22133] | External switch off (Output 5) [5.22133] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22134` | `out5_p3_button` | Funktion des externen Tasters (Ausgang 5) [5.22134] | External push button function (Output 5) [5.22134] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22135` | `out5_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 5) [5.22135] | Fixed limit or other reading as limit (Output 5) [5.22135] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22136` | `out5_p3_t_input` | Temperatureingang für Messwert (Ausgang 5) [5.22136] | Temperature input for measurement (Output 5) [5.22136] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22137` | `out5_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 5) [5.22137] | Temperature input for limit (Output 5) [5.22137] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22138` | `out5_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 5) [5.22138] | Reading < limit (Output 5) [5.22138] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22139` | `out5_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 5) [5.22139] | Reading ≥ limit (Output 5) [5.22139] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22140` | `out6_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 6) [5.22140] | Linked switching function (Output 6) [5.22140] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22141` | `out6_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 6) [5.22141] | Fixed limit or other reading as limit (Output 6) [5.22141] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22142` | `out6_p1_t_input` | Temperatureingang für Messwert (Ausgang 6) [5.22142] | Temperature input for measurement (Output 6) [5.22142] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22143` | `out6_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 6) [5.22143] | Temperature input for limit (Output 6) [5.22143] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22144` | `out6_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 6) [5.22144] | Reading < limit (Output 6) [5.22144] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22145` | `out6_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 6) [5.22145] | Reading ≥ limit (Output 6) [5.22145] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22146` | `out6_p2_type` | Programm-Typ (Ausgang 6) [5.22146] | Type of program (Output 6) [5.22146] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22147` | `out6_p2_input` | Verwendeter Schalt-Eingang (Ausgang 6) [5.22147] | Used switch input (Output 6) [5.22147] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22148` | `out6_p2_output` | Anderer Ausgang (Ausgang 6) [5.22148] | Other Output (Output 6) [5.22148] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22149` | `out6_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 6) [5.22149] | Linked switching function (Output 6) [5.22149] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22150` | `out6_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 6) [5.22150] | External switch on (Output 6) [5.22150] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22151` | `out6_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 6) [5.22151] | External switch off (Output 6) [5.22151] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22152` | `out6_p2_button` | Funktion des externen Tasters (Ausgang 6) [5.22152] | External push button function (Output 6) [5.22152] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22153` | `out6_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 6) [5.22153] | Fixed limit or other reading as limit (Output 6) [5.22153] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22154` | `out6_p2_t_input` | Temperatureingang für Messwert (Ausgang 6) [5.22154] | Temperature input for measurement (Output 6) [5.22154] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22155` | `out6_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 6) [5.22155] | Temperature input for limit (Output 6) [5.22155] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22156` | `out6_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 6) [5.22156] | Reading < limit (Output 6) [5.22156] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22157` | `out6_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 6) [5.22157] | Reading ≥ limit (Output 6) [5.22157] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22158` | `out6_p3_type` | Programm-Typ (Ausgang 6) [5.22158] | Type of program (Output 6) [5.22158] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22159` | `out6_p3_input` | Verwendeter Schalt-Eingang (Ausgang 6) [5.22159] | Used switch input (Output 6) [5.22159] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22160` | `out6_p3_output` | Anderer Ausgang (Ausgang 6) [5.22160] | Other Output (Output 6) [5.22160] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22161` | `out6_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 6) [5.22161] | Linked switching function (Output 6) [5.22161] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22162` | `out6_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 6) [5.22162] | External switch on (Output 6) [5.22162] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22163` | `out6_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 6) [5.22163] | External switch off (Output 6) [5.22163] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22164` | `out6_p3_button` | Funktion des externen Tasters (Ausgang 6) [5.22164] | External push button function (Output 6) [5.22164] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22165` | `out6_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 6) [5.22165] | Fixed limit or other reading as limit (Output 6) [5.22165] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22166` | `out6_p3_t_input` | Temperatureingang für Messwert (Ausgang 6) [5.22166] | Temperature input for measurement (Output 6) [5.22166] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22167` | `out6_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 6) [5.22167] | Temperature input for limit (Output 6) [5.22167] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22168` | `out6_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 6) [5.22168] | Reading < limit (Output 6) [5.22168] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22169` | `out6_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 6) [5.22169] | Reading ≥ limit (Output 6) [5.22169] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22170` | `out7_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 7) [5.22170] | Linked switching function (Output 7) [5.22170] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22171` | `out7_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 7) [5.22171] | Fixed limit or other reading as limit (Output 7) [5.22171] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22172` | `out7_p1_t_input` | Temperatureingang für Messwert (Ausgang 7) [5.22172] | Temperature input for measurement (Output 7) [5.22172] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22173` | `out7_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 7) [5.22173] | Temperature input for limit (Output 7) [5.22173] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22174` | `out7_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 7) [5.22174] | Reading < limit (Output 7) [5.22174] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22175` | `out7_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 7) [5.22175] | Reading ≥ limit (Output 7) [5.22175] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22176` | `out7_p2_type` | Programm-Typ (Ausgang 7) [5.22176] | Type of program (Output 7) [5.22176] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22177` | `out7_p2_input` | Verwendeter Schalt-Eingang (Ausgang 7) [5.22177] | Used switch input (Output 7) [5.22177] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22178` | `out7_p2_output` | Anderer Ausgang (Ausgang 7) [5.22178] | Other Output (Output 7) [5.22178] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22179` | `out7_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 7) [5.22179] | Linked switching function (Output 7) [5.22179] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22180` | `out7_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 7) [5.22180] | External switch on (Output 7) [5.22180] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22181` | `out7_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 7) [5.22181] | External switch off (Output 7) [5.22181] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22182` | `out7_p2_button` | Funktion des externen Tasters (Ausgang 7) [5.22182] | External push button function (Output 7) [5.22182] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22183` | `out7_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 7) [5.22183] | Fixed limit or other reading as limit (Output 7) [5.22183] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22184` | `out7_p2_t_input` | Temperatureingang für Messwert (Ausgang 7) [5.22184] | Temperature input for measurement (Output 7) [5.22184] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22185` | `out7_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 7) [5.22185] | Temperature input for limit (Output 7) [5.22185] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22186` | `out7_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 7) [5.22186] | Reading < limit (Output 7) [5.22186] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22187` | `out7_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 7) [5.22187] | Reading ≥ limit (Output 7) [5.22187] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22188` | `out7_p3_type` | Programm-Typ (Ausgang 7) [5.22188] | Type of program (Output 7) [5.22188] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22189` | `out7_p3_input` | Verwendeter Schalt-Eingang (Ausgang 7) [5.22189] | Used switch input (Output 7) [5.22189] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22190` | `out7_p3_output` | Anderer Ausgang (Ausgang 7) [5.22190] | Other Output (Output 7) [5.22190] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22191` | `out7_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 7) [5.22191] | Linked switching function (Output 7) [5.22191] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22192` | `out7_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 7) [5.22192] | External switch on (Output 7) [5.22192] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22193` | `out7_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 7) [5.22193] | External switch off (Output 7) [5.22193] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22194` | `out7_p3_button` | Funktion des externen Tasters (Ausgang 7) [5.22194] | External push button function (Output 7) [5.22194] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22195` | `out7_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 7) [5.22195] | Fixed limit or other reading as limit (Output 7) [5.22195] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22196` | `out7_p3_t_input` | Temperatureingang für Messwert (Ausgang 7) [5.22196] | Temperature input for measurement (Output 7) [5.22196] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22197` | `out7_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 7) [5.22197] | Temperature input for limit (Output 7) [5.22197] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22198` | `out7_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 7) [5.22198] | Reading < limit (Output 7) [5.22198] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22199` | `out7_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 7) [5.22199] | Reading ≥ limit (Output 7) [5.22199] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22200` | `out8_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 8) [5.22200] | Linked switching function (Output 8) [5.22200] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22201` | `out8_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 8) [5.22201] | Fixed limit or other reading as limit (Output 8) [5.22201] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22202` | `out8_p1_t_input` | Temperatureingang für Messwert (Ausgang 8) [5.22202] | Temperature input for measurement (Output 8) [5.22202] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22203` | `out8_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 8) [5.22203] | Temperature input for limit (Output 8) [5.22203] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22204` | `out8_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 8) [5.22204] | Reading < limit (Output 8) [5.22204] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22205` | `out8_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 8) [5.22205] | Reading ≥ limit (Output 8) [5.22205] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22206` | `out8_p2_type` | Programm-Typ (Ausgang 8) [5.22206] | Type of program (Output 8) [5.22206] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22207` | `out8_p2_input` | Verwendeter Schalt-Eingang (Ausgang 8) [5.22207] | Used switch input (Output 8) [5.22207] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22208` | `out8_p2_output` | Anderer Ausgang (Ausgang 8) [5.22208] | Other Output (Output 8) [5.22208] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22209` | `out8_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 8) [5.22209] | Linked switching function (Output 8) [5.22209] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22210` | `out8_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 8) [5.22210] | External switch on (Output 8) [5.22210] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22211` | `out8_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 8) [5.22211] | External switch off (Output 8) [5.22211] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22212` | `out8_p2_button` | Funktion des externen Tasters (Ausgang 8) [5.22212] | External push button function (Output 8) [5.22212] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22213` | `out8_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 8) [5.22213] | Fixed limit or other reading as limit (Output 8) [5.22213] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22214` | `out8_p2_t_input` | Temperatureingang für Messwert (Ausgang 8) [5.22214] | Temperature input for measurement (Output 8) [5.22214] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22215` | `out8_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 8) [5.22215] | Temperature input for limit (Output 8) [5.22215] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22216` | `out8_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 8) [5.22216] | Reading < limit (Output 8) [5.22216] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22217` | `out8_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 8) [5.22217] | Reading ≥ limit (Output 8) [5.22217] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22218` | `out8_p3_type` | Programm-Typ (Ausgang 8) [5.22218] | Type of program (Output 8) [5.22218] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22219` | `out8_p3_input` | Verwendeter Schalt-Eingang (Ausgang 8) [5.22219] | Used switch input (Output 8) [5.22219] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22220` | `out8_p3_output` | Anderer Ausgang (Ausgang 8) [5.22220] | Other Output (Output 8) [5.22220] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22221` | `out8_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 8) [5.22221] | Linked switching function (Output 8) [5.22221] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22222` | `out8_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 8) [5.22222] | External switch on (Output 8) [5.22222] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22223` | `out8_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 8) [5.22223] | External switch off (Output 8) [5.22223] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22224` | `out8_p3_button` | Funktion des externen Tasters (Ausgang 8) [5.22224] | External push button function (Output 8) [5.22224] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22225` | `out8_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 8) [5.22225] | Fixed limit or other reading as limit (Output 8) [5.22225] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22226` | `out8_p3_t_input` | Temperatureingang für Messwert (Ausgang 8) [5.22226] | Temperature input for measurement (Output 8) [5.22226] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22227` | `out8_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 8) [5.22227] | Temperature input for limit (Output 8) [5.22227] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22228` | `out8_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 8) [5.22228] | Reading < limit (Output 8) [5.22228] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22229` | `out8_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 8) [5.22229] | Reading ≥ limit (Output 8) [5.22229] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22230` | `out9_p1_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 9) [5.22230] | Linked switching function (Output 9) [5.22230] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22231` | `out9_p1_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 9) [5.22231] | Fixed limit or other reading as limit (Output 9) [5.22231] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22232` | `out9_p1_t_input` | Temperatureingang für Messwert (Ausgang 9) [5.22232] | Temperature input for measurement (Output 9) [5.22232] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22233` | `out9_p1_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 9) [5.22233] | Temperature input for limit (Output 9) [5.22233] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22234` | `out9_p1_t_below_limit` | Messwert < Grenzwert (Ausgang 9) [5.22234] | Reading < limit (Output 9) [5.22234] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22235` | `out9_p1_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 9) [5.22235] | Reading ≥ limit (Output 9) [5.22235] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22236` | `out9_p2_type` | Programm-Typ (Ausgang 9) [5.22236] | Type of program (Output 9) [5.22236] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22237` | `out9_p2_input` | Verwendeter Schalt-Eingang (Ausgang 9) [5.22237] | Used switch input (Output 9) [5.22237] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22238` | `out9_p2_output` | Anderer Ausgang (Ausgang 9) [5.22238] | Other Output (Output 9) [5.22238] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22239` | `out9_p2_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 9) [5.22239] | Linked switching function (Output 9) [5.22239] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22240` | `out9_p2_action_if_cond_true` | Externer Schalter ein (Ausgang 9) [5.22240] | External switch on (Output 9) [5.22240] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22241` | `out9_p2_action_if_cond_false` | Externer Schalter aus (Ausgang 9) [5.22241] | External switch off (Output 9) [5.22241] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22242` | `out9_p2_button` | Funktion des externen Tasters (Ausgang 9) [5.22242] | External push button function (Output 9) [5.22242] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22243` | `out9_p2_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 9) [5.22243] | Fixed limit or other reading as limit (Output 9) [5.22243] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22244` | `out9_p2_t_input` | Temperatureingang für Messwert (Ausgang 9) [5.22244] | Temperature input for measurement (Output 9) [5.22244] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22245` | `out9_p2_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 9) [5.22245] | Temperature input for limit (Output 9) [5.22245] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22246` | `out9_p2_t_below_limit` | Messwert < Grenzwert (Ausgang 9) [5.22246] | Reading < limit (Output 9) [5.22246] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22247` | `out9_p2_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 9) [5.22247] | Reading ≥ limit (Output 9) [5.22247] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22248` | `out9_p3_type` | Programm-Typ (Ausgang 9) [5.22248] | Type of program (Output 9) [5.22248] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22249` | `out9_p3_input` | Verwendeter Schalt-Eingang (Ausgang 9) [5.22249] | Used switch input (Output 9) [5.22249] | Firmware | select |  |  | 7231 | ja | – | – | both |
| `5.22250` | `out9_p3_output` | Anderer Ausgang (Ausgang 9) [5.22250] | Other Output (Output 9) [5.22250] | Firmware | select |  |  | 7292 | ja | – | – | both |
| `5.22251` | `out9_p3_other_universal_output` | Verknüpfte Schaltfunktion (Ausgang 9) [5.22251] | Linked switching function (Output 9) [5.22251] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22252` | `out9_p3_action_if_cond_true` | Externer Schalter ein (Ausgang 9) [5.22252] | External switch on (Output 9) [5.22252] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22253` | `out9_p3_action_if_cond_false` | Externer Schalter aus (Ausgang 9) [5.22253] | External switch off (Output 9) [5.22253] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22254` | `out9_p3_button` | Funktion des externen Tasters (Ausgang 9) [5.22254] | External push button function (Output 9) [5.22254] | Firmware | select |  |  | 7235 | ja | – | – | both |
| `5.22255` | `out9_p3_t_limit_type` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 9) [5.22255] | Fixed limit or other reading as limit (Output 9) [5.22255] | Firmware | select |  |  | 7499 | ja | – | – | both |
| `5.22256` | `out9_p3_t_input` | Temperatureingang für Messwert (Ausgang 9) [5.22256] | Temperature input for measurement (Output 9) [5.22256] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22257` | `out9_p3_t_limit_input` | Temperatureingang für Grenzwert (Ausgang 9) [5.22257] | Temperature input for limit (Output 9) [5.22257] | Firmware | select |  |  | 7006 | ja | – | – | both |
| `5.22258` | `out9_p3_t_below_limit` | Messwert < Grenzwert (Ausgang 9) [5.22258] | Reading < limit (Output 9) [5.22258] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22259` | `out9_p3_t_above_limit` | Messwert ≥ Grenzwert (Ausgang 9) [5.22259] | Reading ≥ limit (Output 9) [5.22259] | Firmware | select |  |  | 7234 | ja | – | – | both |
| `5.22260` | `out1_t1_active` | Ausgang 1 Zeitschaltuhr 1: aktiv | Output 1 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22261` | `out1_t2_active` | Ausgang 1 Zeitschaltuhr 2: aktiv | Output 1 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22262` | `out1_t3_active` | Ausgang 1 Zeitschaltuhr 3: aktiv | Output 1 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22263` | `out1_t4_active` | Ausgang 1 Zeitschaltuhr 4: aktiv | Output 1 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22264` | `out1_t5_active` | Ausgang 1 Zeitschaltuhr 5: aktiv | Output 1 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22265` | `out1_t6_active` | Ausgang 1 Zeitschaltuhr 6: aktiv | Output 1 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22266` | `out2_t1_active` | Ausgang 2 Zeitschaltuhr 1: aktiv | Output 2 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22267` | `out2_t2_active` | Ausgang 2 Zeitschaltuhr 2: aktiv | Output 2 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22268` | `out2_t3_active` | Ausgang 2 Zeitschaltuhr 3: aktiv | Output 2 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22269` | `out2_t4_active` | Ausgang 2 Zeitschaltuhr 4: aktiv | Output 2 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22270` | `out2_t5_active` | Ausgang 2 Zeitschaltuhr 5: aktiv | Output 2 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22271` | `out2_t6_active` | Ausgang 2 Zeitschaltuhr 6: aktiv | Output 2 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22272` | `out3_t1_active` | Ausgang 3 Zeitschaltuhr 1: aktiv | Output 3 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22273` | `out3_t2_active` | Ausgang 3 Zeitschaltuhr 2: aktiv | Output 3 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22274` | `out3_t3_active` | Ausgang 3 Zeitschaltuhr 3: aktiv | Output 3 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22275` | `out3_t4_active` | Ausgang 3 Zeitschaltuhr 4: aktiv | Output 3 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22276` | `out3_t5_active` | Ausgang 3 Zeitschaltuhr 5: aktiv | Output 3 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22277` | `out3_t6_active` | Ausgang 3 Zeitschaltuhr 6: aktiv | Output 3 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22278` | `out4_t1_active` | Ausgang 4 Zeitschaltuhr 1: aktiv | Output 4 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22279` | `out4_t2_active` | Ausgang 4 Zeitschaltuhr 2: aktiv | Output 4 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22280` | `out4_t3_active` | Ausgang 4 Zeitschaltuhr 3: aktiv | Output 4 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22281` | `out4_t4_active` | Ausgang 4 Zeitschaltuhr 4: aktiv | Output 4 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22282` | `out4_t5_active` | Ausgang 4 Zeitschaltuhr 5: aktiv | Output 4 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22283` | `out4_t6_active` | Ausgang 4 Zeitschaltuhr 6: aktiv | Output 4 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22284` | `out5_t1_active` | Ausgang 5 Zeitschaltuhr 1: aktiv | Output 5 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22285` | `out5_t2_active` | Ausgang 5 Zeitschaltuhr 2: aktiv | Output 5 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22286` | `out5_t3_active` | Ausgang 5 Zeitschaltuhr 3: aktiv | Output 5 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22287` | `out5_t4_active` | Ausgang 5 Zeitschaltuhr 4: aktiv | Output 5 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22288` | `out5_t5_active` | Ausgang 5 Zeitschaltuhr 5: aktiv | Output 5 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22289` | `out5_t6_active` | Ausgang 5 Zeitschaltuhr 6: aktiv | Output 5 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22290` | `out6_t1_active` | Ausgang 6 Zeitschaltuhr 1: aktiv | Output 6 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22291` | `out6_t2_active` | Ausgang 6 Zeitschaltuhr 2: aktiv | Output 6 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22292` | `out6_t3_active` | Ausgang 6 Zeitschaltuhr 3: aktiv | Output 6 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22293` | `out6_t4_active` | Ausgang 6 Zeitschaltuhr 4: aktiv | Output 6 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22294` | `out6_t5_active` | Ausgang 6 Zeitschaltuhr 5: aktiv | Output 6 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22295` | `out6_t6_active` | Ausgang 6 Zeitschaltuhr 6: aktiv | Output 6 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22296` | `out7_t1_active` | Ausgang 7 Zeitschaltuhr 1: aktiv | Output 7 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22297` | `out7_t2_active` | Ausgang 7 Zeitschaltuhr 2: aktiv | Output 7 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22298` | `out7_t3_active` | Ausgang 7 Zeitschaltuhr 3: aktiv | Output 7 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22299` | `out7_t4_active` | Ausgang 7 Zeitschaltuhr 4: aktiv | Output 7 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22300` | `out7_t5_active` | Ausgang 7 Zeitschaltuhr 5: aktiv | Output 7 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22301` | `out7_t6_active` | Ausgang 7 Zeitschaltuhr 6: aktiv | Output 7 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22302` | `out8_t1_active` | Ausgang 8 Zeitschaltuhr 1: aktiv | Output 8 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22303` | `out8_t2_active` | Ausgang 8 Zeitschaltuhr 2: aktiv | Output 8 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22304` | `out8_t3_active` | Ausgang 8 Zeitschaltuhr 3: aktiv | Output 8 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22305` | `out8_t4_active` | Ausgang 8 Zeitschaltuhr 4: aktiv | Output 8 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22306` | `out8_t5_active` | Ausgang 8 Zeitschaltuhr 5: aktiv | Output 8 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22307` | `out8_t6_active` | Ausgang 8 Zeitschaltuhr 6: aktiv | Output 8 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22308` | `out9_t1_active` | Ausgang 9 Zeitschaltuhr 1: aktiv | Output 9 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22309` | `out9_t2_active` | Ausgang 9 Zeitschaltuhr 2: aktiv | Output 9 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22310` | `out9_t3_active` | Ausgang 9 Zeitschaltuhr 3: aktiv | Output 9 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22311` | `out9_t4_active` | Ausgang 9 Zeitschaltuhr 4: aktiv | Output 9 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22312` | `out9_t5_active` | Ausgang 9 Zeitschaltuhr 5: aktiv | Output 9 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22313` | `out9_t6_active` | Ausgang 9 Zeitschaltuhr 6: aktiv | Output 9 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22314` | `out10_t1_active` | Ausgang 10 Zeitschaltuhr 1: aktiv | Output 10 timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22315` | `out10_t2_active` | Ausgang 10 Zeitschaltuhr 2: aktiv | Output 10 timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22316` | `out10_t3_active` | Ausgang 10 Zeitschaltuhr 3: aktiv | Output 10 timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22317` | `out10_t4_active` | Ausgang 10 Zeitschaltuhr 4: aktiv | Output 10 timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22318` | `out10_t5_active` | Ausgang 10 Zeitschaltuhr 5: aktiv | Output 10 timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22319` | `out10_t6_active` | Ausgang 10 Zeitschaltuhr 6: aktiv | Output 10 timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22320` | `pump_t1_active` | Filterpumpe Zeitschaltuhr 1: aktiv | Filter pump timer 1: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22321` | `pump_t2_active` | Filterpumpe Zeitschaltuhr 2: aktiv | Filter pump timer 2: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22322` | `pump_t3_active` | Filterpumpe Zeitschaltuhr 3: aktiv | Filter pump timer 3: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22323` | `pump_t4_active` | Filterpumpe Zeitschaltuhr 4: aktiv | Filter pump timer 4: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22324` | `pump_t5_active` | Filterpumpe Zeitschaltuhr 5: aktiv | Filter pump timer 5: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22325` | `pump_t6_active` | Filterpumpe Zeitschaltuhr 6: aktiv | Filter pump timer 6: active | Firmware | switch |  |  | 7005 | ja | ja | ja | both |
| `5.22326` | `mqtt_active` | MQTT Datenkommunikation für App verwenden | Use MQTT data communication for App | Firmware | switch |  |  | 7005 | ja | – | – | both |
| `5.22327` | `btc_buttons` | Betriebsart Schwallwasserbehälter | Balance Tank Control Mode of Operation | Firmware | select |  |  | 7407 | ja | – | – | both |
| `5.22328` | `btc_mode_menu` | Schwallwasserbehältersteuerung (btc mode menu) | Balance Tank Control (btc mode menu) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.22329` | `btc_buttons_in_context_menu` | Schwallwasserbehältersteuerung (btc buttons in context menu) | Balance Tank Control (btc buttons in context menu) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.22330` | `backwash_mode_menu` | Rückspülung (backwash mode menu) | Backwash (backwash mode menu) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.22331` | `backwash_buttons_in_context_menu` | Rückspülung (backwash buttons in context menu) | Backwash (backwash buttons in context menu) | Firmware | switch |  |  | 7003 | ja | – | – | both |
| `5.22332` | `backwash_btc_trigger_armed` | Rückspülung BTC-Auslöser scharf | Backwash BTC trigger armed | abgeleitet | switch |  |  | 7003 | ja | – | – | both |
| `6.10501` | `remote_username_input` | Benutzername | Username | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10502` | `remote_password_input` | Passwort | Password | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10504` | `remote_user_1` | Benutzername 1 (Fernzugriff) | Username 1 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10505` | `remote_user_2` | Benutzername 2 (Fernzugriff) | Username 2 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10506` | `remote_user_3` | Benutzername 3 (Fernzugriff) | Username 3 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10507` | `remote_user_4` | Benutzername 4 (Fernzugriff) | Username 4 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10508` | `remote_user_5` | Benutzername 5 (Fernzugriff) | Username 5 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10509` | `remote_user_6` | Benutzername 6 (Fernzugriff) | Username 6 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10510` | `remote_user_7` | Benutzername 7 (Fernzugriff) | Username 7 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10511` | `remote_user_8` | Benutzername 8 (Fernzugriff) | Username 8 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10513` | `remote_user_9` | Benutzername 9 (Fernzugriff) | Username 9 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10514` | `remote_user_10` | Benutzername 10 (Fernzugriff) | Username 10 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10515` | `remote_user_11` | Benutzername 11 (Fernzugriff) | Username 11 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10516` | `remote_user_12` | Benutzername 12 (Fernzugriff) | Username 12 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10517` | `remote_password_1` | Passwort 1 (Fernzugriff) | Password 1 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10518` | `remote_password_2` | Passwort 2 (Fernzugriff) | Password 2 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10519` | `remote_password_3` | Passwort 3 (Fernzugriff) | Password 3 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10520` | `remote_password_4` | Passwort 4 (Fernzugriff) | Password 4 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10521` | `remote_password_5` | Passwort 5 (Fernzugriff) | Password 5 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10522` | `remote_password_6` | Passwort 6 (Fernzugriff) | Password 6 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10523` | `remote_password_7` | Passwort 7 (Fernzugriff) | Password 7 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10524` | `remote_password_8` | Passwort 8 (Fernzugriff) | Password 8 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10525` | `remote_password_9` | Passwort 9 (Fernzugriff) | Password 9 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10526` | `remote_password_10` | Passwort 10 (Fernzugriff) | Password 10 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10527` | `remote_password_11` | Passwort 11 (Fernzugriff) | Password 11 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10528` | `remote_password_12` | Passwort 12 (Fernzugriff) | Password 12 (remote access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10529` | `local_user_1` | Benutzername 1 (Menü-Zugriff) | Username 1 (menu access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10530` | `local_user_2` | Benutzername 2 (Menü-Zugriff) | Username 2 (menu access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10531` | `local_user_3` | Benutzername 3 (Menü-Zugriff) | Username 3 (menu access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10532` | `local_user_4` | Benutzername 4 (Menü-Zugriff) | Username 4 (menu access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10533` | `pc_name` | Geräte-Name | Controller Name | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10534` | `out1_name` | Ausgang 1 Name | Output 1 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10535` | `out2_name` | Ausgang 2 Name | Output 2 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10536` | `serial_no_prefix` | Serien-Nr. (Prefix) | Serial No. (Prefix) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10537` | `ip_address` | Lokale IP-(Netzwerk-) Adresse (ip address) | Local IP (network) address (ip address) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10538` | `ip_netmask` | Subnetzmaske (ip netmask) | Subnet mask (ip netmask) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10539` | `ip_gateway` | Standard Gateway (Netzwerk-Router) (ip gateway) | Standard gateway (ip gateway) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10540` | `ip_dns_server` | DNS Server (Netzwerk-Router) (ip dns server) | DNS server (Network router) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10541` | `email_address_1` | e-mail Empfänger 1 (email address 1) | e-mail recipient 1 | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10542` | `email_address_2` | e-mail Empfänger 2 (email address 2) | e-mail recipient 2 | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10543` | `email_address_3` | e-mail Empfänger 3 (email address 3) | e-mail recipient 3 | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10544` | `ip_address_fake` | Lokale IP-(Netzwerk-) Adresse (ip address fake) | Local IP (network) address (ip address fake) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10545` | `ip_netmask_fake` | Subnetzmaske (ip netmask fake) | Subnet mask (ip netmask fake) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10546` | `ip_gateway_fake` | Standard Gateway (Netzwerk-Router) (ip gateway fake) | Standard gateway (ip gateway fake) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10547` | `ip_dns_server_fake` | DNS Server (Netzwerk-Router) (ip dns server fake) | DNS server | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10548` | `email_smtp_server` | SMTP Server:Port | SMTP Server:Port | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10549` | `email_smtp_user` | SMTP Benutzername | SMTP Username | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10550` | `email_smtp_password` | SMTP Passwort | SMTP Password | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10551` | `email_sender_address` | e-mail Absender-Adresse | PM5 e-mail sender address | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10552` | `email_sender_name` | e-mail Absender-Name | PM5 e-mail sender name | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10553` | `config_name_on_usb` | Dateiname auf dem USB-Stick (config name on usb) | Filename on USB stick (config name on usb) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10554` | `my_image_1` | Name für 'My Image 1' | Name for 'My Image 1' | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10555` | `my_image_2` | Name für 'My Image 2' | Name for 'My Image 2' | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10556` | `my_image_3` | Name für 'My Image 3' | Name for 'My Image 3' | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10557` | `my_image_4` | Name für 'My Image 4' | Name for 'My Image 4' | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10558` | `out3_name` | Ausgang 3 Name | Output 3 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10559` | `out4_name` | Ausgang 4 Name | Output 4 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10560` | `eventlog_name_on_usb` | Dateiname auf dem USB-Stick (eventlog name on usb) | Filename on USB stick (eventlog name on usb) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10561` | `local_user_5` | Benutzername 5 (Menü-Zugriff) | Username 5 (menu access) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10562` | `config_name` | Name der System-Konfiguration | System configuration name | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10563` | `serial_no_complete` | Geräte-Serien-Nr. setzen | Set Serial No. | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10564` | `webportal_pin` | Webportal-PIN | Web portal PIN | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10565` | `webportal_url` | Webportal-URL | Web portal URL | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10566` | `webportal_port` | Webportal Port (VPN) | Web portal Port (VPN) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10567` | `out5_name` | Ausgang 5 Name | Output 5 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10568` | `out6_name` | Ausgang 6 Name | Output 6 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10569` | `out7_name` | Ausgang 7 Name | Output 7 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10570` | `out8_name` | Ausgang 8 Name | Output 8 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10571` | `out9_name` | Ausgang 9 Name | Output 9 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10572` | `out10_name` | Ausgang 10 Name | Output 10 name | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10573` | `backwash_name` | Name | Name | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10574` | `url_password_1` | Passwort für Login per URL (url password 1) | Password for login with URL (url password 1) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10575` | `url_password_2` | Passwort für Login per URL (url password 2) | Password for login with URL (url password 2) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10576` | `url_password_3` | Passwort für Login per URL (url password 3) | Password for login with URL (url password 3) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10577` | `url_password_4` | Passwort für Login per URL (url password 4) | Password for login with URL (url password 4) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10578` | `url_password_5` | Passwort für Login per URL (url password 5) | Password for login with URL (url password 5) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10579` | `email_smtp_server_wp` | Webportal E-Mail IP Adresse | Web portal e-mail IP address | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10580` | `email_smtp_user_wp` | Webportal E-Mail Benutzername | Web portal e-mail user name | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10581` | `email_smtp_password_wp` | Webportal E-Mail Passwort | Web portal e-mail password | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10582` | `email_sender_address_wp` | Webportal E-Mail Adresse | Web portal e-mail address | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10583` | `webportal_url_new` | Webportal-URL (neu) | Web portal URL (new) | Firmware | sensor |  |  |  | ja | – | – | both |
| `6.10584` | `in1_name` | Bezeichnung für Eingang IN 1 | Name for input IN 1 | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10585` | `in2_name` | Bezeichnung für Eingang IN 2 | Name for input IN 2 | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10586` | `in3_name` | Bezeichnung für Eingang IN 3 | Name for input IN 3 | Firmware | text |  |  |  | ja | ja | ja | both |
| `6.10587` | `in4_name` | Bezeichnung für Eingang IN 4 | Name for input IN 4 | Firmware | text |  |  |  | ja | ja | ja | both |
| `8.2002` | `al_delay` | Alarm Startverzögerung | Alarm start delay | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2003` | `al_flow` | Alarm Durchfluss | Alarm flow | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2004` | `al_circulation` | Alarm Umwälzung | Alarm circulation | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2005` | `al_ph_upper` | Alarm pH oberer Grenzwert | Alarm pH upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2006` | `al_ph_lower` | Alarm pH unterer Grenzwert | Alarm pH lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2007` | `al_ph_level` | Alarm pH Füllstand | Alarm pH level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2008` | `al_ph_level_warning` | Alarm pH Füllstand Vorwarnung | Alarm pH level warning | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2009` | `al_ph_dostime` | Alarm pH Dosierzeit überschritten | Alarm pH dosing time exceeded | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2010` | `al_cl_upper` | Alarm Chlor oberer Grenzwert | Alarm Chlorine upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2011` | `al_cl_lower` | Alarm Chlor unterer Grenzwert | Alarm Chlorine lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2012` | `al_cl_level` | Alarm Chlor Füllstand | Alarm Chlorine level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2013` | `al_cl_level_warning` | Alarm Chlor Füllstand Vorwarnung | Alarm Chlorine level warning | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2014` | `al_cl_dostime` | Alarm Chlor Dosierzeit überschritten | Alarm Chlorine dosing time exceeded | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2015` | `al_br_upper` | Alarm Brom oberer Grenzwert | Alarm Bromine upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2016` | `al_br_lower` | Alarm Brom unterer Grenzwert | Alarm Bromine lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2017` | `al_br_level` | Alarm Brom Füllstand | Alarm Bromine level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2018` | `al_br_dostime` | Alarm Brom Dosierzeit überschritten | Alarm Bromine dosing time exceeded | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2019` | `al_mv_upper` | Alarm Redox oberer Grenzwert | Alarm Redox upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2020` | `al_mv_lower` | Alarm Redox unterer Grenzwert | Alarm Redox lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2021` | `al_mv_level` | Alarm Redox Füllstand | Alarm Redox level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2022` | `al_mv_level_warning` | Alarm Redox Füllstand Vorwarnung | Alarm Redox level warning | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2023` | `al_mv_dostime` | Alarm Redox Dosierzeit überschritten | Alarm Redox dosing time exceeded | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2024` | `al_o2_level` | Alarm Sauerstoff Füllstand | Alarm Oxygen level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2025` | `al_o2_level_warning` | Alarm Sauerstoff Füllstand Vorwarnung | Alarm Oxygen level warning | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2026` | `al_t_upper` | Alarm Temperatur oberer Grenzwert | Alarm Temperature upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2027` | `al_t_lower` | Alarm Temperatur unterer Grenzwert | Alarm Temperature lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2028` | `al_t1_upper` | Alarm Temperatur 1 oberer Grenzwert | Alarm Temperature 1 upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2029` | `al_t1_lower` | Alarm Temperatur 1 unterer Grenzwert | Alarm Temperature 1 lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2030` | `al_t2_upper` | Alarm Temperatur 2 oberer Grenzwert | Alarm Temperature 2 upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2031` | `al_t2_lower` | Alarm Temperatur 2 unterer Grenzwert | Alarm Temperature 2 lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2032` | `al_t3_upper` | Alarm Temperatur 3 oberer Grenzwert | Alarm Temperature 3 upper limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2033` | `al_t3_lower` | Alarm Temperatur 3 unterer Grenzwert | Alarm Temperature 3 lower limit | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2034` | `al_battery` | Alarm Batterie | Alarm battery | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2035` | `al_level_ph_plus` | Alarm pH-Plus Füllstand | Alarm pH plus level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2036` | `al_level_warning_ph_plus` | Alarm pH-Plus Füllstand Vorwarnung | Alarm pH plus level warning | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2037` | `al_level_ph_minus` | Alarm pH-Minus Füllstand | Alarm pH minus level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2038` | `al_level_warning_ph_minus` | Alarm pH-Minus Füllstand Vorwarnung | Alarm pH minus level warning | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2039` | `al_level_flock` | Alarm Flockmittel Füllstand | Alarm Flocculant level | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2040` | `al_out1_on_time` | Alarm Ausgang 1 Einschaltdauer | Alarm Output 1 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2041` | `al_out2_on_time` | Alarm Ausgang 2 Einschaltdauer | Alarm Output 2 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2042` | `al_out3_on_time` | Alarm Ausgang 3 Einschaltdauer | Alarm Output 3 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2043` | `al_out4_on_time` | Alarm Ausgang 4 Einschaltdauer | Alarm Output 4 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2044` | `al_out5_on_time` | Alarm Ausgang 5 Einschaltdauer | Alarm Output 5 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2045` | `al_out6_on_time` | Alarm Ausgang 6 Einschaltdauer | Alarm Output 6 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2046` | `al_out7_on_time` | Alarm Ausgang 7 Einschaltdauer | Alarm Output 7 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2047` | `al_out8_on_time` | Alarm Ausgang 8 Einschaltdauer | Alarm Output 8 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2048` | `al_out9_on_time` | Alarm Ausgang 9 Einschaltdauer | Alarm Output 9 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2049` | `al_out10_on_time` | Alarm Ausgang 10 Einschaltdauer | Alarm Output 10 on time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2050` | `al_btc_refill_time` | Alarm BTC Nachfüllzeit | Alarm BTC refill time | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2054` | `service_ph_cal` | Service pH Kalibrierung | Service pH calibration | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2055` | `service_ph_hose` | Service pH Schlauch | Service pH hose | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2056` | `service_ph_probe` | Service pH Sonde | Service pH probe | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2057` | `service_cl_cal` | Service Chlor Kalibrierung | Service Chlorine calibration | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2058` | `service_cl_hose` | Service Chlor Schlauch | Service Chlorine hose | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2059` | `service_cl_probe` | Service Chlor Sonde | Service Chlorine probe | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2060` | `service_br_cal` | Service Brom Kalibrierung | Service Bromine calibration | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2061` | `service_br_hose` | Service Brom Schlauch | Service Bromine hose | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2062` | `service_br_probe` | Service Brom Sonde | Service Bromine probe | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2063` | `service_mv_cal` | Service Redox Kalibrierung | Service Redox calibration | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2064` | `service_mv_hose` | Service Redox Schlauch | Service Redox hose | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2065` | `service_mv_probe` | Service Redox Sonde | Service Redox probe | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2066` | `service_o2_hose` | Service Sauerstoff Schlauch | Service Oxygen hose | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2067` | `service_t_cal` | Service Temperatur Kalibrierung | Service Temperature calibration | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2095` | `manual_dos_ph` | Handdosierung pH | Manual dosing pH | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2096` | `manual_dos_cl` | Handdosierung Chlor | Manual dosing Chlorine | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2097` | `manual_dos_mv` | Handdosierung Redox | Manual dosing Redox | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2098` | `manual_dos_o2_x1` | Handdosierung Sauerstoff 1 | Manual dosing Oxygen 1 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2099` | `manual_dos_o2_x2` | Handdosierung Sauerstoff 2 | Manual dosing Oxygen 2 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2100` | `manual_dos_o2_x3` | Handdosierung Sauerstoff 3 | Manual dosing Oxygen 3 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2101` | `start_calibration` | Kalibrierung starten | Start calibration | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2102` | `apply_data` | Daten übernehmen | Apply data | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2103` | `plus_one_hour` | Eine Stunde vor | One hour forward | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2104` | `minus_one_hour` | Eine Stunde zurück | One hour back | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2105` | `pc_test_sms` | Test-SMS senden | Send test SMS | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2106` | `on_off` | Ein/Aus | On/Off | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2107` | `default_reset` | Auf Standardwerte zurücksetzen | Reset to defaults | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2108` | `factory_reset` | Auf Werkseinstellungen zurücksetzen | Factory reset | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2109` | `log_reset` | Protokoll zurücksetzen | Reset log | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2110` | `default_store` | Standardwerte speichern | Store defaults | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2111` | `wait_ph` | Warte auf pH | Waiting for pH | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2112` | `system_test` | Systemtest | System test | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2113` | `display_test_ok` | Displaytest bestanden | Display test passed | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2114` | `digital_in_status_1` | Status Digitaleingänge 1 | Digital input status 1 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2115` | `digital_in_status_2` | Status Digitaleingänge 2 | Digital input status 2 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2116` | `fill_dataram` | Datenspeicher füllen | Fill data memory | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2117` | `print_eventlog` | Ereignisprotokoll drucken | Print event log | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2118` | `msg_please_wait` | Bitte warten | Please wait | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2119` | `o2_go_to_main_dos` | Zur Hauptdosierung Sauerstoff | Go to main oxygen dosing | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2120` | `o2_go_to_dos1` | Zur Sauerstoffdosierung 1 | Go to oxygen dosing 1 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2121` | `o2_go_to_dos2` | Zur Sauerstoffdosierung 2 | Go to oxygen dosing 2 | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2122` | `o2_reset` | Sauerstoffdosierung zurücksetzen | Reset oxygen dosing | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2123` | `al_flow_short` | Alarm Durchfluss (kurz) | Alarm flow (short) | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2124` | `al_level_short` | Alarm Füllstand (kurz) | Alarm level (short) | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2125` | `al_list_ok` | Meldungsliste: alles in Ordnung | Message list: all clear | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2126` | `al_list_alarms` | Meldungsliste: Alarme | Message list: alarms | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2127` | `al_list_flow` | Meldungsliste: Durchfluss | Message list: flow | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2128` | `al_list_level` | Meldungsliste: Füllstand | Message list: level | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2129` | `al_list_level_warning_ph` | Meldungsliste: pH Füllstand Vorwarnung | Message list: pH level warning | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2130` | `al_list_dostime` | Meldungsliste: Dosierzeit überschritten | Message list: dosing time exceeded | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2131` | `al_list_upper` | Meldungsliste: oberer Grenzwert | Message list: upper limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2132` | `al_list_lower` | Meldungsliste: unterer Grenzwert | Message list: lower limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2133` | `al_list_battery` | Meldungsliste: Batterie | Message list: battery | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2134` | `al_list_empty` | Meldungsliste: leer | Message list: empty | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2135` | `al_list_more` | Meldungsliste: weitere | Message list: more | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2136` | `status_ok` | Status in Ordnung | Status OK | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2137` | `test_send_pdf_mail` | Test: PDF per E-Mail senden | Test: send PDF by e-mail | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2138` | `test_create_pdf` | Test: PDF erzeugen | Test: create PDF | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2139` | `test_create_png` | Test: PNG erzeugen | Test: create PNG | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2140` | `out1_timer_start` | Ausgang 1 Zeitschaltuhr Start | Output 1 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2141` | `out1_timer_stop` | Ausgang 1 Zeitschaltuhr Stopp | Output 1 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2142` | `out2_timer_start` | Ausgang 2 Zeitschaltuhr Start | Output 2 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2143` | `out2_timer_stop` | Ausgang 2 Zeitschaltuhr Stopp | Output 2 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2144` | `out3_timer_start` | Ausgang 3 Zeitschaltuhr Start | Output 3 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2145` | `out3_timer_stop` | Ausgang 3 Zeitschaltuhr Stopp | Output 3 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2146` | `out4_timer_start` | Ausgang 4 Zeitschaltuhr Start | Output 4 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2147` | `out4_timer_stop` | Ausgang 4 Zeitschaltuhr Stopp | Output 4 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2148` | `al_list_level_warning_cl` | Meldungsliste: Chlor Füllstand Vorwarnung | Message list: Chlorine level warning | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2149` | `al_list_level_warning_mv` | Meldungsliste: Redox Füllstand Vorwarnung | Message list: Redox level warning | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2150` | `al_list_level_warning_o2` | Meldungsliste: Temperatur 2 Füllstand Vorwarnung | Message list: Temperature 2 level warning | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2151` | `al_list_upper_t1` | Meldungsliste: Temperatur 1 oberer Grenzwert | Message list: Temperature 1 upper limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2152` | `al_list_lower_t1` | Meldungsliste: Temperatur 1 unterer Grenzwert | Message list: Temperature 1 lower limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2153` | `al_list_upper_t2` | Meldungsliste: Temperatur 2 oberer Grenzwert | Message list: Temperature 2 upper limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2154` | `al_list_lower_t2` | Meldungsliste: Temperatur 2 unterer Grenzwert | Message list: Temperature 2 lower limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2155` | `al_list_upper_t3` | Meldungsliste: Temperatur 3 oberer Grenzwert | Message list: Temperature 3 upper limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2156` | `al_list_lower_t3` | Meldungsliste: Temperatur 3 unterer Grenzwert | Message list: Temperature 3 lower limit | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2157` | `al_list_level_warning_ph_minus` | Meldungsliste: pH-Minus Füllstand Vorwarnung | Message list: pH minus level warning | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2158` | `al_list_level_warning_ph_plus` | Meldungsliste: pH-Plus Füllstand Vorwarnung | Message list: pH plus level warning | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2159` | `al_list_level_ph_minus` | Meldungsliste: pH-Minus Füllstand | Message list: pH minus level | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2160` | `al_list_level_ph_plus` | Meldungsliste: pH-Plus Füllstand | Message list: pH plus level | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2161` | `set_ntp_time` | Zeit über NTP stellen | Set time via NTP | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2162` | `clear_database` | Datenbank löschen | Clear database | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2163` | `clear_eventlog` | Ereignisprotokoll löschen | Clear event log | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2164` | `out5_timer_start` | Ausgang 5 Zeitschaltuhr Start | Output 5 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2165` | `out5_timer_stop` | Ausgang 5 Zeitschaltuhr Stopp | Output 5 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2166` | `out6_timer_start` | Ausgang 6 Zeitschaltuhr Start | Output 6 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2167` | `out6_timer_stop` | Ausgang 6 Zeitschaltuhr Stopp | Output 6 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2168` | `out7_timer_start` | Ausgang 7 Zeitschaltuhr Start | Output 7 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2169` | `out7_timer_stop` | Ausgang 7 Zeitschaltuhr Stopp | Output 7 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2170` | `out8_timer_start` | Ausgang 8 Zeitschaltuhr Start | Output 8 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2171` | `out8_timer_stop` | Ausgang 8 Zeitschaltuhr Stopp | Output 8 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2172` | `out9_timer_start` | Ausgang 9 Zeitschaltuhr Start | Output 9 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2173` | `out9_timer_stop` | Ausgang 9 Zeitschaltuhr Stopp | Output 9 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2174` | `out10_timer_start` | Ausgang 10 Zeitschaltuhr Start | Output 10 Timer start | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2175` | `out10_timer_stop` | Ausgang 10 Zeitschaltuhr Stopp | Output 10 Timer stop | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2177` | `al_in1_on` | Alarm Eingang 1 ein | Alarm Input 1 on | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2178` | `al_in1_off` | Alarm Eingang 1 aus | Alarm Input 1 off | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2179` | `al_in2_on` | Alarm Eingang 2 ein | Alarm Input 2 on | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2180` | `al_in2_off` | Alarm Eingang 2 aus | Alarm Input 2 off | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2181` | `al_in3_on` | Alarm Eingang 3 ein | Alarm Input 3 on | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2182` | `al_in3_off` | Alarm Eingang 3 aus | Alarm Input 3 off | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2183` | `al_in4_on` | Alarm Eingang 4 ein | Alarm Input 4 on | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2184` | `al_in4_off` | Alarm Eingang 4 aus | Alarm Input 4 off | abgeleitet | binary_sensor |  |  |  | – | ja | ja | both |
| `8.2186` | `al_backwash_failed_pump` | Alarm Rückspülung fehlgeschlagen (Pumpe) | Alarm Backwash failed (pump) | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `8.2187` | `al_backwash_failed_pool_tank` | Alarm Rückspülung fehlgeschlagen (Schwallwasserbehälter) | Alarm Backwash failed (surge tank) | abgeleitet | binary_sensor |  |  |  | – | – | – | both |
| `25.8501` | `current` | Uhrzeit | Time | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8502` | `out1_on_time_1` | Ausgang 1 Zeitschaltuhr 1: Einschaltzeit | Output 1 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8503` | `out1_on_time_2` | Ausgang 1 Zeitschaltuhr 2: Einschaltzeit | Output 1 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8504` | `out1_on_time_3` | Ausgang 1 Zeitschaltuhr 3: Einschaltzeit | Output 1 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8505` | `out1_off_time_1` | Ausgang 1 Zeitschaltuhr 1: Ausschaltzeit | Output 1 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8506` | `out1_off_time_2` | Ausgang 1 Zeitschaltuhr 2: Ausschaltzeit | Output 1 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8507` | `out1_off_time_3` | Ausgang 1 Zeitschaltuhr 3: Ausschaltzeit | Output 1 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8508` | `out2_on_time_1` | Ausgang 2 Zeitschaltuhr 1: Einschaltzeit | Output 2 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8509` | `out2_on_time_2` | Ausgang 2 Zeitschaltuhr 2: Einschaltzeit | Output 2 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8510` | `out2_on_time_3` | Ausgang 2 Zeitschaltuhr 3: Einschaltzeit | Output 2 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8511` | `out2_off_time_1` | Ausgang 2 Zeitschaltuhr 1: Ausschaltzeit | Output 2 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8512` | `out2_off_time_2` | Ausgang 2 Zeitschaltuhr 2: Ausschaltzeit | Output 2 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8513` | `out2_off_time_3` | Ausgang 2 Zeitschaltuhr 3: Ausschaltzeit | Output 2 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8514` | `o2_addon_time` | Uhrzeit Zusatz-Dosierungen | Clock time | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8515` | `out3_on_time_1` | Ausgang 3 Zeitschaltuhr 1: Einschaltzeit | Output 3 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8516` | `out3_on_time_2` | Ausgang 3 Zeitschaltuhr 2: Einschaltzeit | Output 3 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8517` | `out3_on_time_3` | Ausgang 3 Zeitschaltuhr 3: Einschaltzeit | Output 3 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8518` | `out3_off_time_1` | Ausgang 3 Zeitschaltuhr 1: Ausschaltzeit | Output 3 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8519` | `out3_off_time_2` | Ausgang 3 Zeitschaltuhr 2: Ausschaltzeit | Output 3 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8520` | `out3_off_time_3` | Ausgang 3 Zeitschaltuhr 3: Ausschaltzeit | Output 3 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8521` | `out4_on_time_1` | Ausgang 4 Zeitschaltuhr 1: Einschaltzeit | Output 4 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8522` | `out4_on_time_2` | Ausgang 4 Zeitschaltuhr 2: Einschaltzeit | Output 4 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8523` | `out4_on_time_3` | Ausgang 4 Zeitschaltuhr 3: Einschaltzeit | Output 4 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8524` | `out4_off_time_1` | Ausgang 4 Zeitschaltuhr 1: Ausschaltzeit | Output 4 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8525` | `out4_off_time_2` | Ausgang 4 Zeitschaltuhr 2: Ausschaltzeit | Output 4 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8526` | `out4_off_time_3` | Ausgang 4 Zeitschaltuhr 3: Ausschaltzeit | Output 4 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8527` | `flock_on_time_1` | Einschaltzeit (1) (flock on time 1) | Switch-on time (1) (flock on time 1) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8528` | `flock_on_time_2` | Einschaltzeit (2) (flock on time 2) | Switch-on time (2) (flock on time 2) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8529` | `flock_on_time_3` | Einschaltzeit (3) (flock on time 3) | Switch-on time (3) (flock on time 3) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8530` | `flock_off_time_1` | Ausschaltzeit (1) (flock off time 1) | Switch-off time (1) (flock off time 1) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8531` | `flock_off_time_2` | Ausschaltzeit (2) (flock off time 2) | Switch-off time (2) (flock off time 2) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8532` | `flock_off_time_3` | Ausschaltzeit (3) (flock off time 3) | Switch-off time (3) (flock off time 3) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8533` | `pump_on_time_1` | Filterpumpe Zeitschaltuhr 1: Einschaltzeit | Filter pump timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8534` | `pump_on_time_2` | Filterpumpe Zeitschaltuhr 2: Einschaltzeit | Filter pump timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8535` | `pump_on_time_3` | Filterpumpe Zeitschaltuhr 3: Einschaltzeit | Filter pump timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8536` | `pump_off_time_1` | Filterpumpe Zeitschaltuhr 1: Ausschaltzeit | Filter pump timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8537` | `pump_off_time_2` | Filterpumpe Zeitschaltuhr 2: Ausschaltzeit | Filter pump timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8538` | `pump_off_time_3` | Filterpumpe Zeitschaltuhr 3: Ausschaltzeit | Filter pump timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8539` | `pump_on_time_4` | Filterpumpe Zeitschaltuhr 4: Einschaltzeit | Filter pump timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8540` | `pump_on_time_5` | Filterpumpe Zeitschaltuhr 5: Einschaltzeit | Filter pump timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8541` | `pump_on_time_6` | Filterpumpe Zeitschaltuhr 6: Einschaltzeit | Filter pump timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8542` | `pump_off_time_4` | Filterpumpe Zeitschaltuhr 4: Ausschaltzeit | Filter pump timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8543` | `pump_off_time_5` | Filterpumpe Zeitschaltuhr 5: Ausschaltzeit | Filter pump timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8544` | `pump_off_time_6` | Filterpumpe Zeitschaltuhr 6: Ausschaltzeit | Filter pump timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8545` | `eco_on_time_1` | Einschaltzeit (1) (eco on time 1) | Switch-on time (1) (eco on time 1) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8546` | `eco_on_time_2` | Einschaltzeit (2) (eco on time 2) | Switch-on time (2) (eco on time 2) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8547` | `eco_on_time_3` | Einschaltzeit (3) (eco on time 3) | Switch-on time (3) (eco on time 3) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8548` | `eco_off_time_1` | Ausschaltzeit (1) (eco off time 1) | Switch-off time (1) (eco off time 1) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8549` | `eco_off_time_2` | Ausschaltzeit (2) (eco off time 2) | Switch-off time (2) (eco off time 2) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8550` | `eco_off_time_3` | Ausschaltzeit (3) (eco off time 3) | Switch-off time (3) (eco off time 3) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8551` | `out1_on_time_4` | Ausgang 1 Zeitschaltuhr 4: Einschaltzeit | Output 1 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8552` | `out1_on_time_5` | Ausgang 1 Zeitschaltuhr 5: Einschaltzeit | Output 1 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8553` | `out1_on_time_6` | Ausgang 1 Zeitschaltuhr 6: Einschaltzeit | Output 1 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8554` | `out1_off_time_4` | Ausgang 1 Zeitschaltuhr 4: Ausschaltzeit | Output 1 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8555` | `out1_off_time_5` | Ausgang 1 Zeitschaltuhr 5: Ausschaltzeit | Output 1 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8556` | `out1_off_time_6` | Ausgang 1 Zeitschaltuhr 6: Ausschaltzeit | Output 1 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8557` | `out2_on_time_4` | Ausgang 2 Zeitschaltuhr 4: Einschaltzeit | Output 2 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8558` | `out2_on_time_5` | Ausgang 2 Zeitschaltuhr 5: Einschaltzeit | Output 2 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8559` | `out2_on_time_6` | Ausgang 2 Zeitschaltuhr 6: Einschaltzeit | Output 2 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8560` | `out2_off_time_4` | Ausgang 2 Zeitschaltuhr 4: Ausschaltzeit | Output 2 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8561` | `out2_off_time_5` | Ausgang 2 Zeitschaltuhr 5: Ausschaltzeit | Output 2 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8562` | `out2_off_time_6` | Ausgang 2 Zeitschaltuhr 6: Ausschaltzeit | Output 2 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8563` | `out3_on_time_4` | Ausgang 3 Zeitschaltuhr 4: Einschaltzeit | Output 3 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8564` | `out3_on_time_5` | Ausgang 3 Zeitschaltuhr 5: Einschaltzeit | Output 3 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8565` | `out3_on_time_6` | Ausgang 3 Zeitschaltuhr 6: Einschaltzeit | Output 3 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8566` | `out3_off_time_4` | Ausgang 3 Zeitschaltuhr 4: Ausschaltzeit | Output 3 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8567` | `out3_off_time_5` | Ausgang 3 Zeitschaltuhr 5: Ausschaltzeit | Output 3 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8568` | `out3_off_time_6` | Ausgang 3 Zeitschaltuhr 6: Ausschaltzeit | Output 3 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8569` | `out4_on_time_4` | Ausgang 4 Zeitschaltuhr 4: Einschaltzeit | Output 4 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8570` | `out4_on_time_5` | Ausgang 4 Zeitschaltuhr 5: Einschaltzeit | Output 4 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8571` | `out4_on_time_6` | Ausgang 4 Zeitschaltuhr 6: Einschaltzeit | Output 4 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8572` | `out4_off_time_4` | Ausgang 4 Zeitschaltuhr 4: Ausschaltzeit | Output 4 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8573` | `out4_off_time_5` | Ausgang 4 Zeitschaltuhr 5: Ausschaltzeit | Output 4 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8574` | `out4_off_time_6` | Ausgang 4 Zeitschaltuhr 6: Ausschaltzeit | Output 4 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8575` | `eco_on_time_4` | Einschaltzeit (4) (eco on time 4) | Switch-on time (4) (eco on time 4) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8576` | `eco_on_time_5` | Einschaltzeit (5) (eco on time 5) | Switch-on time (5) (eco on time 5) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8577` | `eco_on_time_6` | Einschaltzeit (6) (eco on time 6) | Switch-on time (6) (eco on time 6) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8578` | `eco_off_time_4` | Ausschaltzeit (4) (eco off time 4) | Switch-off time (4) (eco off time 4) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8579` | `eco_off_time_5` | Ausschaltzeit (5) (eco off time 5) | Switch-off time (5) (eco off time 5) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8580` | `eco_off_time_6` | Ausschaltzeit (6) (eco off time 6) | Switch-off time(6) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8581` | `out5_on_time_1` | Ausgang 5 Zeitschaltuhr 1: Einschaltzeit | Output 5 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8582` | `out5_on_time_2` | Ausgang 5 Zeitschaltuhr 2: Einschaltzeit | Output 5 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8583` | `out5_on_time_3` | Ausgang 5 Zeitschaltuhr 3: Einschaltzeit | Output 5 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8584` | `out5_on_time_4` | Ausgang 5 Zeitschaltuhr 4: Einschaltzeit | Output 5 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8585` | `out5_on_time_5` | Ausgang 5 Zeitschaltuhr 5: Einschaltzeit | Output 5 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8586` | `out5_on_time_6` | Ausgang 5 Zeitschaltuhr 6: Einschaltzeit | Output 5 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8587` | `out5_off_time_1` | Ausgang 5 Zeitschaltuhr 1: Ausschaltzeit | Output 5 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8588` | `out5_off_time_2` | Ausgang 5 Zeitschaltuhr 2: Ausschaltzeit | Output 5 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8589` | `out5_off_time_3` | Ausgang 5 Zeitschaltuhr 3: Ausschaltzeit | Output 5 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8590` | `out5_off_time_4` | Ausgang 5 Zeitschaltuhr 4: Ausschaltzeit | Output 5 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8591` | `out5_off_time_5` | Ausgang 5 Zeitschaltuhr 5: Ausschaltzeit | Output 5 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8592` | `out5_off_time_6` | Ausgang 5 Zeitschaltuhr 6: Ausschaltzeit | Output 5 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8593` | `out6_on_time_1` | Ausgang 6 Zeitschaltuhr 1: Einschaltzeit | Output 6 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8594` | `out6_on_time_2` | Ausgang 6 Zeitschaltuhr 2: Einschaltzeit | Output 6 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8595` | `out6_on_time_3` | Ausgang 6 Zeitschaltuhr 3: Einschaltzeit | Output 6 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8596` | `out6_on_time_4` | Ausgang 6 Zeitschaltuhr 4: Einschaltzeit | Output 6 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8597` | `out6_on_time_5` | Ausgang 6 Zeitschaltuhr 5: Einschaltzeit | Output 6 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8598` | `out6_on_time_6` | Ausgang 6 Zeitschaltuhr 6: Einschaltzeit | Output 6 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8599` | `out6_off_time_1` | Ausgang 6 Zeitschaltuhr 1: Ausschaltzeit | Output 6 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8600` | `out6_off_time_2` | Ausgang 6 Zeitschaltuhr 2: Ausschaltzeit | Output 6 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8601` | `out6_off_time_3` | Ausgang 6 Zeitschaltuhr 3: Ausschaltzeit | Output 6 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8602` | `out6_off_time_4` | Ausgang 6 Zeitschaltuhr 4: Ausschaltzeit | Output 6 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8603` | `out6_off_time_5` | Ausgang 6 Zeitschaltuhr 5: Ausschaltzeit | Output 6 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8604` | `out6_off_time_6` | Ausgang 6 Zeitschaltuhr 6: Ausschaltzeit | Output 6 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8605` | `out7_on_time_1` | Ausgang 7 Zeitschaltuhr 1: Einschaltzeit | Output 7 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8606` | `out7_on_time_2` | Ausgang 7 Zeitschaltuhr 2: Einschaltzeit | Output 7 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8607` | `out7_on_time_3` | Ausgang 7 Zeitschaltuhr 3: Einschaltzeit | Output 7 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8608` | `out7_on_time_4` | Ausgang 7 Zeitschaltuhr 4: Einschaltzeit | Output 7 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8609` | `out7_on_time_5` | Ausgang 7 Zeitschaltuhr 5: Einschaltzeit | Output 7 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8610` | `out7_on_time_6` | Ausgang 7 Zeitschaltuhr 6: Einschaltzeit | Output 7 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8611` | `out7_off_time_1` | Ausgang 7 Zeitschaltuhr 1: Ausschaltzeit | Output 7 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8612` | `out7_off_time_2` | Ausgang 7 Zeitschaltuhr 2: Ausschaltzeit | Output 7 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8613` | `out7_off_time_3` | Ausgang 7 Zeitschaltuhr 3: Ausschaltzeit | Output 7 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8614` | `out7_off_time_4` | Ausgang 7 Zeitschaltuhr 4: Ausschaltzeit | Output 7 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8615` | `out7_off_time_5` | Ausgang 7 Zeitschaltuhr 5: Ausschaltzeit | Output 7 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8616` | `out7_off_time_6` | Ausgang 7 Zeitschaltuhr 6: Ausschaltzeit | Output 7 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8617` | `out8_on_time_1` | Ausgang 8 Zeitschaltuhr 1: Einschaltzeit | Output 8 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8618` | `out8_on_time_2` | Ausgang 8 Zeitschaltuhr 2: Einschaltzeit | Output 8 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8619` | `out8_on_time_3` | Ausgang 8 Zeitschaltuhr 3: Einschaltzeit | Output 8 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8620` | `out8_on_time_4` | Ausgang 8 Zeitschaltuhr 4: Einschaltzeit | Output 8 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8621` | `out8_on_time_5` | Ausgang 8 Zeitschaltuhr 5: Einschaltzeit | Output 8 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8622` | `out8_on_time_6` | Ausgang 8 Zeitschaltuhr 6: Einschaltzeit | Output 8 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8623` | `out8_off_time_1` | Ausgang 8 Zeitschaltuhr 1: Ausschaltzeit | Output 8 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8624` | `out8_off_time_2` | Ausgang 8 Zeitschaltuhr 2: Ausschaltzeit | Output 8 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8625` | `out8_off_time_3` | Ausgang 8 Zeitschaltuhr 3: Ausschaltzeit | Output 8 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8626` | `out8_off_time_4` | Ausgang 8 Zeitschaltuhr 4: Ausschaltzeit | Output 8 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8627` | `out8_off_time_5` | Ausgang 8 Zeitschaltuhr 5: Ausschaltzeit | Output 8 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8628` | `out8_off_time_6` | Ausgang 8 Zeitschaltuhr 6: Ausschaltzeit | Output 8 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8629` | `out9_on_time_1` | Ausgang 9 Zeitschaltuhr 1: Einschaltzeit | Output 9 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8630` | `out9_on_time_2` | Ausgang 9 Zeitschaltuhr 2: Einschaltzeit | Output 9 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8631` | `out9_on_time_3` | Ausgang 9 Zeitschaltuhr 3: Einschaltzeit | Output 9 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8632` | `out9_on_time_4` | Ausgang 9 Zeitschaltuhr 4: Einschaltzeit | Output 9 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8633` | `out9_on_time_5` | Ausgang 9 Zeitschaltuhr 5: Einschaltzeit | Output 9 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8634` | `out9_on_time_6` | Ausgang 9 Zeitschaltuhr 6: Einschaltzeit | Output 9 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8635` | `out9_off_time_1` | Ausgang 9 Zeitschaltuhr 1: Ausschaltzeit | Output 9 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8636` | `out9_off_time_2` | Ausgang 9 Zeitschaltuhr 2: Ausschaltzeit | Output 9 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8637` | `out9_off_time_3` | Ausgang 9 Zeitschaltuhr 3: Ausschaltzeit | Output 9 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8638` | `out9_off_time_4` | Ausgang 9 Zeitschaltuhr 4: Ausschaltzeit | Output 9 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8639` | `out9_off_time_5` | Ausgang 9 Zeitschaltuhr 5: Ausschaltzeit | Output 9 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8640` | `out9_off_time_6` | Ausgang 9 Zeitschaltuhr 6: Ausschaltzeit | Output 9 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8641` | `out10_on_time_1` | Ausgang 10 Zeitschaltuhr 1: Einschaltzeit | Output 10 timer 1: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8642` | `out10_on_time_2` | Ausgang 10 Zeitschaltuhr 2: Einschaltzeit | Output 10 timer 2: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8643` | `out10_on_time_3` | Ausgang 10 Zeitschaltuhr 3: Einschaltzeit | Output 10 timer 3: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8644` | `out10_on_time_4` | Ausgang 10 Zeitschaltuhr 4: Einschaltzeit | Output 10 timer 4: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8645` | `out10_on_time_5` | Ausgang 10 Zeitschaltuhr 5: Einschaltzeit | Output 10 timer 5: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8646` | `out10_on_time_6` | Ausgang 10 Zeitschaltuhr 6: Einschaltzeit | Output 10 timer 6: switch-on time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8647` | `out10_off_time_1` | Ausgang 10 Zeitschaltuhr 1: Ausschaltzeit | Output 10 timer 1: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8648` | `out10_off_time_2` | Ausgang 10 Zeitschaltuhr 2: Ausschaltzeit | Output 10 timer 2: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8649` | `out10_off_time_3` | Ausgang 10 Zeitschaltuhr 3: Ausschaltzeit | Output 10 timer 3: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8650` | `out10_off_time_4` | Ausgang 10 Zeitschaltuhr 4: Ausschaltzeit | Output 10 timer 4: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8651` | `out10_off_time_5` | Ausgang 10 Zeitschaltuhr 5: Ausschaltzeit | Output 10 timer 5: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8652` | `out10_off_time_6` | Ausgang 10 Zeitschaltuhr 6: Ausschaltzeit | Output 10 timer 6: switch-off time | Firmware | time |  |  |  | ja | ja | ja | both |
| `25.8653` | `backwash` | Startzeit (backwash) | Start time (backwash) | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8654` | `pump_off_time` | Intervallbetrieb \| Ausschaltdauer [hh:mm] | Intermittent operation \| OFF time [hh:mm] | Firmware | sensor |  |  |  | ja | – | – | both |
| `25.8655` | `pump_on_time` | Intervallbetrieb \| Einschaltdauer [hh:mm] | Intermittent operation \| ON time [hh:mm] | Firmware | sensor |  |  |  | ja | – | – | both |

## Auswahlmöglichkeiten

Per MQTT wird der Code übertragen, nicht die Beschriftung.

| Thema | Bezeichnung (de) | Möglichkeiten |
|---|---|---|
| `5.5001` | Quittierung Flow-Alarm (al cfg quitt flow analyt) | 7007=Auto, 7008=Hand |
| `5.5002` | Quittierung Flow-Alarm (al cfg quitt flow pm) | 7007=Auto, 7008=Hand |
| `5.5003` | Dosierung bei Niveau-Alarm | 7003=Ja, 7004=Nein |
| `5.5004` | Niveau-Alarm pH (al cfg level ph pm) | 7005=Aktiv, 7006=Inaktiv |
| `5.5005` | Niveau-Alarm pH (al cfg level ph analyt) | 7005=Aktiv, 7006=Inaktiv |
| `5.5006` | Niveau-Alarm Chlor | 7005=Aktiv, 7006=Inaktiv |
| `5.5007` | Niveau-Alarm Brom | 7005=Aktiv, 7006=Inaktiv |
| `5.5008` | Niveau-Alarm Redox (Chlor) | 7005=Aktiv, 7006=Inaktiv |
| `5.5009` | Niveau-Alarm Redox (Brom) | 7005=Aktiv, 7006=Inaktiv |
| `5.5010` | Niveau-Alarm O2 (BayroSoft) | 7005=Aktiv, 7006=Inaktiv |
| `5.5011` | Akust. Signal bei Flow-Alarm (al cfg sound flow pm) | 7005=Aktiv, 7006=Inaktiv |
| `5.5012` | Akust. Signal bei Flow-Alarm (al cfg sound flow analyt) | 7005=Aktiv, 7006=Inaktiv |
| `5.5013` | Akust. Signal bei Niveau-Alarm | 7005=Aktiv, 7006=Inaktiv |
| `5.5014` | Akust. Signal bei sonstigen Alarmen | 7005=Aktiv, 7006=Inaktiv |
| `5.5015` | Druckschalter Umwälzung an IN1 [6] | 7005=Aktiv, 7006=Inaktiv |
| `5.5016` | Akust. Signal bei Service-Meldungen | 7005=Aktiv, 7006=Inaktiv |
| `5.5017` | Betriebsart pH | 7007=Auto, 7002=Aus |
| `5.5018` | Betriebsart Chlor | 7007=Auto, 7002=Aus |
| `5.5019` | Betriebsart Brom | 7007=Auto, 7002=Aus |
| `5.5020` | Betriebsart Redox (mV) | 7007=Auto, 7002=Aus |
| `5.5021` | Betriebsart O2 (BayroSoft) | 7007=Auto, 7002=Aus |
| `5.5022` | Dosierrichtung pH (ph dos config) | 7118=D+, 7119=D-, 7120=(D+/D-) |
| `5.5023` | Dosierrichtung Chlor (cl dos config) | 7118=D+, 7119=D- |
| `5.5024` | Dosierrichtung Brom (br dos config) | 7118=D+, 7119=D- |
| `5.5025` | Dosierrichtung mV (Redox) | 7118=D+, 7119=D- |
| `5.5026` | Dosierrichtung Hand-Dosierung | 7118=D+, 7119=D- |
| `5.5027` | Pumpentyp pH | 7147=Standard (ein/aus), 7148=Dosier-Impulse |
| `5.5028` | Pumpentyp Chlor | 7147=Standard (ein/aus), 7148=Dosier-Impulse |
| `5.5029` | Pumpentyp Brom | 7147=Standard (ein/aus), 7148=Dosier-Impulse |
| `5.5030` | Pumpentyp Redox (Chlor) | 7147=Standard (ein/aus), 7148=Dosier-Impulse |
| `5.5031` | Pumpentyp O2 (BayroSoft) | 7147=Standard (ein/aus), 7148=Dosier-Impulse |
| `5.5032` | Pumpenkonfiguration pH | 7149=0,5 l/h, 7150=0,9 l/h, 7374=1,25 l/h, 7151=1,5 l/h, 7153=2,8 l/h, 7152=3 l/h, 7154=3,14 l/h, 7375=4,4 l/h, 7155=6 l/h, 7156=Manuell |
| `5.5033` | Pumpenkonfiguration Chlor | 7149=0,5 l/h, 7150=0,9 l/h, 7374=1,25 l/h, 7151=1,5 l/h, 7153=2,8 l/h, 7152=3 l/h, 7154=3,14 l/h, 7375=4,4 l/h, 7155=6 l/h, 7156=Manuell |
| `5.5034` | Dosierleistung Brom (br hose cfg) | 7149=0,5 l/h, 7150=0,9 l/h, 7374=1,25 l/h, 7151=1,5 l/h, 7153=2,8 l/h, 7152=3 l/h, 7154=3,14 l/h, 7375=4,4 l/h, 7155=6 l/h, 7156=Manuell |
| `5.5035` | Pumpenkonfiguration Redox (Chlor) | 7149=0,5 l/h, 7150=0,9 l/h, 7374=1,25 l/h, 7151=1,5 l/h, 7153=2,8 l/h, 7152=3 l/h, 7154=3,14 l/h, 7375=4,4 l/h, 7155=6 l/h, 7156=Manuell |
| `5.5036` | Pumpenkonfiguration O2 (BayroSoft) | 7149=0,5 l/h, 7150=0,9 l/h, 7374=1,25 l/h, 7151=1,5 l/h, 7153=2,8 l/h, 7152=3 l/h, 7154=3,14 l/h, 7375=4,4 l/h, 7155=6 l/h, 7156=Manuell |
| `5.5037` | Temperatur-Sensor T1 [3] (-20°C-50°C) | 7157=PT1000 (Standard), 7158=KTY83, 7282=KTY16-6 (2kΩ parallel), 7159=Kein Temp.-Sensor |
| `5.5038` | Temperatur-Sensor T2 [4] (-20°C-50°C) | 7157=PT1000 (Standard), 7158=KTY83, 7282=KTY16-6 (2kΩ parallel), 7159=Kein Temp.-Sensor |
| `5.5039` | Temperatur-Sensor T3 [5] (-20°C-99°C) | 7157=PT1000 (Standard), 7158=KTY83, 7282=KTY16-6 (2kΩ parallel), 7159=Kein Temp.-Sensor |
| `5.5040` | Pflegemethode Desinfektion | 7141=Chlor (Cl), 7142=Brom (Br) |
| `5.5041` | Temperatur-Kompensation | 7002=Aus, 7020=Normal, 7021=Hoch |
| `5.5042` | 6s-Dosierung | 7005=Aktiv, 7006=Inaktiv |
| `5.5043` | Haupt-Dosiertag O2 (BayroSoft) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5044` | Wochentage | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5045` | Hand-Dosiermenge | 7160=1-fach, 7161=2-fach, 7162=3-fach, 7163=Manuell |
| `5.5046` | Wochentage (1) (Ausgang 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5047` | Wochentage (2) (Ausgang 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5048` | Wochentage (3) (Ausgang 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5049` | Wochentage (1) (Ausgang 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5050` | Wochentage (2) (Ausgang 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5051` | Wochentage (3) (Ausgang 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5052` | Betriebsart (Ausgang 1) [5.5052] | 7006=Inaktiv, 7001=Ein, 7002=Aus, 7009=Zeitschaltuhr |
| `5.5053` | Betriebsart (Ausgang 2) [5.5053] | 7006=Inaktiv, 7001=Ein, 7002=Aus, 7009=Zeitschaltuhr |
| `5.5054` | Blockierung bei fehlendem Durchfluss (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5055` | Blockierung bei fehlendem Durchfluss (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5056` | Skalierung pH | 7007=Auto, 7008=Hand |
| `5.5057` | Skalierung Chlor | 7007=Auto, 7008=Hand |
| `5.5058` | Skalierung Redox (mV) | 7007=Auto, 7008=Hand |
| `5.5059` | Skalierung Temperatur T | 7007=Auto, 7008=Hand |
| `5.5060` | Skalierung O2 (BayroSoft) | 7007=Auto, 7008=Hand |
| `5.5061` | Benutzer (lokal) | 7101=Kunde (Level 1), 7102=Kunde (Level 2), 7103=Service (Level 3), 7104=Master (Level 4), 7105=Werk (Level 5), 7106=Benutzer 1, 7107=Benutzer 2, 7108=Benutzer 3, 7109=Benutzer 4, 7110=Benutzer 5 |
| `5.5062` | Benutzer (Fernzugriff Session 1) | 7101=Kunde (Level 1), 7102=Kunde (Level 2), 7103=Service (Level 3), 7104=Master (Level 4), 7105=Werk (Level 5), 7106=Benutzer 1, 7107=Benutzer 2, 7108=Benutzer 3, 7109=Benutzer 4, 7110=Benutzer 5 |
| `5.5063` | Benutzer (Fernzugriff Session 2) | 7101=Kunde (Level 1), 7102=Kunde (Level 2), 7103=Service (Level 3), 7104=Master (Level 4), 7105=Werk (Level 5), 7106=Benutzer 1, 7107=Benutzer 2, 7108=Benutzer 3, 7109=Benutzer 4, 7110=Benutzer 5 |
| `5.5064` | Benutzer (Fernzugriff Session 3) | 7101=Kunde (Level 1), 7102=Kunde (Level 2), 7103=Service (Level 3), 7104=Master (Level 4), 7105=Werk (Level 5), 7106=Benutzer 1, 7107=Benutzer 2, 7108=Benutzer 3, 7109=Benutzer 4, 7110=Benutzer 5 |
| `5.5065` | Benutzer (Fernzugriff Session 4) | 7101=Kunde (Level 1), 7102=Kunde (Level 2), 7103=Service (Level 3), 7104=Master (Level 4), 7105=Werk (Level 5), 7106=Benutzer 1, 7107=Benutzer 2, 7108=Benutzer 3, 7109=Benutzer 4, 7110=Benutzer 5 |
| `5.5066` | Kunden Code | 7001=Ein, 7002=Aus |
| `5.5067` | Service Code | 7001=Ein, 7002=Aus |
| `5.5068` | Sommer-/Winterzeit | 7007=Auto, 7008=Hand |
| `5.5069` | Neue Pflegemethode | 7131=PoolManager Cl, 7132=PoolManager Br, 7130=PoolManager O2 |
| `5.5070` | Geräte-Typ | 7368=PoolManager Cl/Br/O2, 7369=PoolManager Cl/Br/O2 (AS), 7370=PoolManager PRO, 7472=PoolManager PRO (REPS), 7125=ANALYT 2, 7127=ANALYT 3, 7371=ANALYT 3 Hotel |
| `5.5071` | Telefon-Nr. 1 | 7005=Aktiv, 7006=Inaktiv |
| `5.5072` | Telefon-Nr. 2 | 7005=Aktiv, 7006=Inaktiv |
| `5.5073` | SMS-PIN | 7005=Aktiv, 7006=Inaktiv |
| `5.5074` | Flow-Alarm-SMS | 7001=Ein, 7002=Aus, 7007=Auto, 7011=Uhrzeit |
| `5.5075` | Strom-Bereich Messwert-Ausgabe | 7143=0-20mA, 7144=4-20mA |
| `5.5076` | Mess-Bereich Chlor | 7145=0-1mg/l, 7146=0-10mg/l |
| `5.5077` | Mess-Bereich Brom | 7145=0-1mg/l, 7146=0-10mg/l |
| `5.5078` | Menü-Sprache | 7033=English, 7032=Deutsch, 7034=Français, 7035=Español, 7036=Italiano, 7037=Русский, 7038=Polski, 7039=Ελληνικά, 7040=Vlaams, 7041=Slovensky, 7042=Latviešu, 7043=Dansk, 7044=Svenska, 7045=Magyar, 7046=Hrvatski, 7047=Português, 7048=Lietuvių |
| `5.5079` | Default-Satz | 7066=Europa, 7067=Schweiz, 7068=United Kingdom (UK), 7069=France, 7070=España, 7071=Deutschland |
| `5.5080` | Default aktivieren | 7003=Ja, 7004=Nein |
| `5.5081` | Erstinbetriebnahme | 7001=Ein, 7002=Aus |
| `5.5082` | Energiespar-Modus (powerdown on off) | 7005=Aktiv, 7006=Inaktiv |
| `5.5083` | Grafik-Demo | 7001=Ein, 7002=Aus |
| `5.5084` | Messwert-Demo | 7001=Ein, 7002=Aus |
| `5.5085` | Alarm-Demo | 7001=Ein, 7002=Aus |
| `5.5086` | Prüfer | 7165=MFE, 7167=JGO, 7164=RED, 7166=MIS, 7168=SJV, 7170=Anderer |
| `5.5087` | IP-Adresse automatisch beziehen | 7171=Nein (manuelle Konfig.) |
| `5.5088` | Hintergrund-Bild | 7173=Seaside Pool, 7174=Cool Water, 7175=Ocean, 7176=BAYROL, 7177=Sunset, 7178=Sea View, 7179=My Image 1, 7180=My Image 2, 7181=My Image 3, 7182=Kein Hintergrund-Bild |
| `5.5089` | Alle Ereignisse anzeigen | 7001=Ein, 7002=Aus |
| `5.5090` | Flow-Alarme anzeigen | 7001=Ein, 7002=Aus |
| `5.5091` | Sonstige Alarme anzeigen | 7001=Ein, 7002=Aus |
| `5.5092` | Kalibrierungen anzeigen | 7001=Ein, 7002=Aus |
| `5.5093` | Parameter-Änderungen anzeigen | 7001=Ein, 7002=Aus |
| `5.5094` | Dosier-Modus pH | 7184=Off, 7183=On, 7185=Dos. Cycle, 7186=Dos. Pulses |
| `5.5095` | Dosier-Modus pH (Dosier-Zyklus) | 7184=Off, 7183=On, 7187=Continuous, 7188=Single cycle |
| `5.5096` | Dosier-Modus pH (Dosier-Impulse) | 7184=Off, 7183=On, 7187=Continuous |
| `5.5097` | Aktivierung (dos mode ph activation) | 7189=Sofort aktivieren, 7190=Nach Zyklus aktivieren |
| `5.5098` | Dosier-Modus Cl | 7184=Off, 7183=On, 7185=Dos. Cycle, 7186=Dos. Pulses |
| `5.5099` | Dosier-Modus Cl (Dosier-Zyklus) | 7184=Off, 7183=On, 7187=Continuous, 7188=Single cycle |
| `5.5100` | Dosier-Modus Cl (Dosier-Impulse) | 7184=Off, 7183=On, 7187=Continuous |
| `5.5101` | Aktivierung (dos mode cl activation) | 7189=Sofort aktivieren, 7190=Nach Zyklus aktivieren |
| `5.5102` | Menü Style | 7191=Transparent Style, 7192=Blue Style, 7193=Metallic Style |
| `5.5103` | Zeitbereich Messwertgrafik | 7200=1 Stunde, 7201=4 Stunden, 7202=12 Stunden, 7203=24 Stunden, 7204=1 Woche |
| `5.5104` | Icon Style | 7194=Icon Style 1, 7195=Icon Style 2, 7196=Icon Style 3 |
| `5.5105` | Messwertgrafik e-mail Empfänger | 7197=e-mail Empfänger 1, 7198=e-mail Empfänger 2, 7199=e-mail Empfänger 3 |
| `5.5106` | e-mail Empfänger 1 (email address 1 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.5107` | e-mail Empfänger 2 (email address 2 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.5108` | e-mail Empfänger 3 (email address 3 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.5109` | Benutzer-Level (Menü-Zugriff) (user level 1) | 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4) |
| `5.5110` | Benutzer-Level (Menü-Zugriff) (user level 2) | 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4) |
| `5.5111` | Benutzer-Level (Menü-Zugriff) (user level 3) | 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4) |
| `5.5112` | Benutzer-Level (Menü-Zugriff) (user level 4) | 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4) |
| `5.5113` | Automatische Speicherung | 7005=Aktiv, 7006=Inaktiv |
| `5.5114` | Neues Bild vom USB-Stick | 7415=7415, 7416=7416, 7417=7417, 7418=7418, 7419=7419, 7420=7420, 7421=7421, 7422=7422, 7423=7423, 7424=7424, 7425=7425, 7426=7426 |
| `5.5115` | Auswahl der Konfiguration | 7212=pm5_config |
| `5.5116` | Automatischer Speicher-Zyklus | 7202=12 Stunden, 7203=24 Stunden |
| `5.5117` | Zu ersetzendes Hintergrundbild | 7213=My Image 1, 7214=My Image 2, 7215=My Image 3 |
| `5.5118` | Wochentage (1) (Ausgang 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5119` | Wochentage (2) (Ausgang 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5120` | Wochentage (3) (Ausgang 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5121` | Wochentage (1) (Ausgang 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5122` | Wochentage (2) (Ausgang 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5123` | Wochentage (3) (Ausgang 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5124` | Betriebsart (Ausgang 3) [5.5124] | 7006=Inaktiv, 7001=Ein, 7002=Aus, 7009=Zeitschaltuhr |
| `5.5125` | Betriebsart (Ausgang 4) [5.5125] | 7006=Inaktiv, 7001=Ein, 7002=Aus, 7009=Zeitschaltuhr |
| `5.5126` | Blockierung bei fehlendem Durchfluss (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5127` | Blockierung bei fehlendem Durchfluss (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5128` | Out 1 (Ausgang 1) [5.5128] | 7001=Ein, 7002=Aus |
| `5.5129` | Out 2 (Ausgang 2) [5.5129] | 7001=Ein, 7002=Aus |
| `5.5130` | Out 3 (Ausgang 3) [5.5130] | 7001=Ein, 7002=Aus |
| `5.5131` | Out 4 (Ausgang 4) [5.5131] | 7001=Ein, 7002=Aus |
| `5.5132` | pH (ph on off x) | 7001=Ein, 7002=Aus |
| `5.5133` | Cl (cl on off x) | 7001=Ein, 7002=Aus |
| `5.5134` | Br (br on off x) | 7001=Ein, 7002=Aus |
| `5.5135` | mV (mv on off x) | 7001=Ein, 7002=Aus |
| `5.5136` | O2 (o2 on off x) | 7001=Ein, 7002=Aus |
| `5.5137` | Verwende (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5138` | Relais-Ausgang (1) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5139` | Verwendeter Schalt-Eingang (Ausgang 1) [5.5139] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5140` | Typ des externen Schalters / Tasters (Ausgang 1) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5141` | Externer Schalter ein (Ausgang 1) [5.5141] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5142` | Externer Schalter aus (Ausgang 1) [5.5142] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5143` | Funktion des externen Tasters (Ausgang 1) [5.5143] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5144` | Verwende (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5145` | Relais-Ausgang (2) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5146` | Verwendeter Schalt-Eingang (Ausgang 2) [5.5146] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5147` | Typ des externen Schalters / Tasters (Ausgang 2) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5148` | Externer Schalter ein (Ausgang 2) [5.5148] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5149` | Externer Schalter aus (Ausgang 2) [5.5149] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5150` | Funktion des externen Tasters (Ausgang 2) [5.5150] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5151` | Verwende (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5152` | Relais-Ausgang (3) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5153` | Verwendeter Schalt-Eingang (Ausgang 3) [5.5153] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5154` | Typ des externen Schalters / Tasters (Ausgang 3) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5155` | Externer Schalter ein (Ausgang 3) [5.5155] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5156` | Externer Schalter aus (Ausgang 3) [5.5156] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5157` | Funktion des externen Tasters (Ausgang 3) [5.5157] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5158` | Verwende (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5159` | Relais-Ausgang (4) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5160` | Verwendeter Schalt-Eingang (Ausgang 4) [5.5160] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5161` | Typ des externen Schalters / Tasters (Ausgang 4) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5162` | Externer Schalter ein (Ausgang 4) [5.5162] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5163` | Externer Schalter aus (Ausgang 4) [5.5163] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5164` | Funktion des externen Tasters (Ausgang 4) [5.5164] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5165` | Verwende Flockmatic-Pumpe | 7005=Aktiv, 7006=Inaktiv |
| `5.5166` | Betriebsart Flockmatic (flock mode) | 7006=Inaktiv, 7001=Ein, 7002=Aus, 7009=Zeitschaltuhr |
| `5.5167` | Flockmatic (flock on off x) | 7001=Ein, 7002=Aus |
| `5.5168` | Relais-Ausgang Flockmatic | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5169` | Blockierung bei fehlendem Durchfluss (flock flow blocking) | 7003=Ja, 7004=Nein |
| `5.5170` | Filterpumpen-Steuerung verwenden | 7005=Aktiv, 7006=Inaktiv |
| `5.5171` | Betriebsart Filterpumpe (pump mode) | 7006=Inaktiv, 7009=Zeitschaltuhr, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5172` | Filterpumpe (pump on off x) | 7001=Ein, 7002=Aus |
| `5.5173` | Relais-Ausgang 'Normal-Betrieb' (pump output normal) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5174` | Relais-Ausgang 'Eco-Betrieb' (pump output eco) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5175` | Relais-Ausgang 'Erhöhte Leistung' | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5176` | Relais-Ausgang 'Filterpumpe ein/aus' | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5177` | Externer Schalter 1 (Filterpumpe) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5178` | Typ des externen Schalters / Tasters 1 | 7217=Ein-/Ausschalter (IN), 7471=Anderer Relais-Ausgang |
| `5.5179` | Externer Schalter 1 ein | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5180` | Externer Schalter 1 aus | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5181` | Funktion des externen Tasters 1 | 7296=Aus / Normal, 7297=Aus/Eco/Normal/Hoch |
| `5.5182` | Ansteuerung der Filter-Pumpe | 7243=Relais-Ansteuerung, 7244=Stromausgang 4-20mA |
| `5.5183` | Stromausgang Filterpumpe | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5184` | Betriebsart der Filterpumpe (1) | 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5185` | Betriebsart der Filterpumpe (2) | 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5186` | Betriebsart der Filterpumpe (3) | 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5187` | Betriebsart der Filterpumpe (4) | 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5188` | Betriebsart der Filterpumpe (5) | 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5189` | Betriebsart der Filterpumpe (6) | 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5190` | Eco-Betrieb (eco active) | 7005=Aktiv, 7006=Inaktiv |
| `5.5191` | Betriebsart Eco-Betrieb (eco mode) | 7006=Inaktiv, 7009=Zeitschaltuhr, 7250=Eco-Betrieb, 7249=Normal-Betrieb |
| `5.5192` | Eco-Betrieb (eco on off x) | 7001=Ein, 7002=Aus |
| `5.5193` | Relais-Ausgang 'Normal-Betrieb' (eco output normal) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5194` | Relais-Ausgang 'Eco-Betrieb' (eco output eco) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5195` | Externer Schalter (Eco-Betrieb) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5196` | Typ des externen Schalters / Tasters (eco switch type) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5197` | Externer Schalter ein (eco switch on) | 7316=Eco-Betrieb, 7317=Normal-Betrieb, 7318=Automatik-Betrieb |
| `5.5198` | Externer Schalter aus (eco switch off) | 7316=Eco-Betrieb, 7317=Normal-Betrieb, 7318=Automatik-Betrieb |
| `5.5199` | Funktion des externen Tasters (eco button) | 7319=Eco-/Normal-Betrieb |
| `5.5200` | Wochentage (1) (flock day of week 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5201` | Wochentage (2) (flock day of week 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5202` | Wochentage (3) (flock day of week 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5203` | Wochentage (1) (pump day of week 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5204` | Wochentage (2) (pump day of week 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5205` | Wochentage (3) (pump day of week 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5206` | Wochentage (4) (pump day of week 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5207` | Wochentage (5) (pump day of week 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5208` | Wochentage (6) (pump day of week 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5209` | Wochentage (1) (eco day of week 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5210` | Wochentage (2) (eco day of week 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5211` | Wochentage (3) (eco day of week 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5212` | Beckenheizung | 7005=Aktiv, 7006=Inaktiv |
| `5.5213` | Betriebsart Beckenheizung | 7006=Inaktiv, 7254=Automatik, 7255=Immer heizen, 7256=Heizung aus |
| `5.5214` | Heizung (heating on off x) | 7001=Ein, 7002=Aus |
| `5.5215` | Temperatur-Eingang Becken (heating t input) | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5216` | Relais-Ausgang 'Heizen' (heating on output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5217` | Relais-Ausgang 'Nicht heizen' (heating off output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5218` | Externer Schalter (Heizung) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5219` | Typ des externen Schalters / Tasters (heating switch type) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5220` | Externer Schalter ein (heating switch on) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5221` | Externer Schalter aus (heating switch off) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5222` | Funktion des externen Tasters (heating button) | 7236=Ausgang ein/aus |
| `5.5223` | Solarheizung | 7005=Aktiv, 7006=Inaktiv |
| `5.5224` | Betriebsart Solarheizung | 7006=Inaktiv, 7257=Automatik, 7258=Dauer-Solarbetrieb, 7259=Solarbetrieb aus |
| `5.5225` | Solar (solar on off x) | 7001=Ein, 7002=Aus |
| `5.5226` | Temperatur-Eingang Becken (solar t input) | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5227` | Temperatur-Eingang Solar | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5228` | Relais-Ausgang 'Heizen' (solar on output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5229` | Relais-Ausgang 'Nicht heizen' (solar off output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5230` | Externer Schalter (Solar) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5231` | Typ des externen Schalters / Tasters (solar switch type) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5232` | Externer Schalter ein (solar switch on) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5233` | Externer Schalter aus (solar switch off) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5234` | Funktion des externen Tasters (solar button) | 7236=Ausgang ein/aus |
| `5.5235` | Kühlung des Beckenwassers | 7005=Aktiv, 7006=Inaktiv |
| `5.5236` | Allgemeine Freigabe (alle Ausgänge) | 7253=Freigabe, 7252=Gesperrt |
| `5.5237` | Master on/off (master on off x) | 7001=Ein, 7002=Aus |
| `5.5238` | Salz-Elektrolyse (salt active) | 7005=Aktiv, 7006=Inaktiv |
| `5.5239` | Betriebsart Salz-Elektrolyse (salt mode) | 7002=Aus, 7266=Steuer-Impulse, 7267=Stromausgang 4-20mA |
| `5.5240` | Salz-Elektrolyse (salt on off x) | 7001=Ein, 7002=Aus |
| `5.5241` | Stromausgang Salzelektrolyse | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5242` | CAN Feature-Box 1 | 7265=Keine |
| `5.5243` | CAN Feature-Box 2 | 7265=Keine |
| `5.5244` | CAN Feature-Box 3 | 7265=Keine |
| `5.5245` | CAN Feature-Box 4 | 7265=Keine |
| `5.5246` | Messwert-Simulation | 7005=Aktiv, 7006=Inaktiv |
| `5.5247` | Benutzer-Level (Menü-Zugriff) (user level 5) | 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4) |
| `5.5248` | Benutzer-Level (Fernzugriff) (remote user 1 level) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5249` | Benutzer-Level (Fernzugriff) (remote user 2 level) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5250` | Benutzer-Level (Fernzugriff) (remote user 3 level) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5251` | Benutzer-Level (Fernzugriff) (remote user 4 level) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5252` | Intervall-Betrieb (1) (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5253` | Intervall-Betrieb (2) (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5254` | Intervall-Betrieb (3) (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5255` | Intervall-Betrieb (1) (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5256` | Intervall-Betrieb (2) (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5257` | Intervall-Betrieb (3) (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5258` | Intervall-Betrieb (1) (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5259` | Intervall-Betrieb (2) (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5260` | Intervall-Betrieb (3) (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5261` | Intervall-Betrieb (1) (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5262` | Intervall-Betrieb (2) (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5263` | Intervall-Betrieb (3) (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5264` | Benutzer-Level für Mode-Menü | 7205=Gast (Level 0), 7206=Kunde (Level 1) |
| `5.5265` | Benutzer-Level für 1-Punkt-Kalibrierung | 7206=Kunde (Level 1), 7207=Kunde (Level 2) |
| `5.5266` | Benutzer-Level für Hand-Dosierung | 7206=Kunde (Level 1), 7207=Kunde (Level 2) |
| `5.5267` | Fernzugriff (Ausgang 1) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5268` | Fernzugriff (Ausgang 2) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5269` | Fernzugriff (Ausgang 3) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5270` | Fernzugriff (Ausgang 4) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5271` | Schnell-Schaltflächen im Mode-Menü (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5272` | Schnell-Schaltflächen im Mode-Menü (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5273` | Schnell-Schaltflächen im Mode-Menü (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5274` | Schnell-Schaltflächen im Mode-Menü (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5275` | Fernzugriff Kalibrierung | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5276` | Fernzugriff Hand-Dosierung | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5277` | Benutzer-Level (Fernzugriff) (remote user 5 level) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5278` | Benutzer-Level 6 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5279` | Benutzer-Level 7 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5280` | Benutzer-Level 8 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5281` | Benutzer-Level 9 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5282` | Benutzer-Level 10 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5283` | Benutzer-Level 11 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5284` | Benutzer-Level 12 (Fernzugriff) | 7006=Inaktiv, 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3), 7209=Master (Level 4), 7210=Werk (Level 5) |
| `5.5285` | Fernzugriff Mode-Menü | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5286` | Fernzugriff Benutzer 1 freigeben | 7003=Ja, 7004=Nein |
| `5.5287` | Fernzugriff Benutzer 2 freigeben | 7003=Ja, 7004=Nein |
| `5.5288` | Fernzugriff Benutzer 3 freigeben | 7003=Ja, 7004=Nein |
| `5.5289` | Fernzugriff Benutzer 4 freigeben | 7003=Ja, 7004=Nein |
| `5.5290` | Fernzugriff Benutzer 5 freigeben | 7003=Ja, 7004=Nein |
| `5.5291` | Eingang für Durchfluss-Überwachung | 7270=Flow [2], 7271=IN 1 [6] / BNC, 7272=Flow [2] & IN 1 [6] / BNC |
| `5.5292` | Optionaler Niveau-Eingang für pH-Plus | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5293` | Angezeigte Event-Kategorien | 7273=Alle Events anzeigen |
| `5.5294` | Funktion Temp.-Sensor T1 [3] | 7006=Inaktiv, 7283=Messwasser, 7284=Beckenwasser, 7285=Solartemperatur, 7286=Luft (Halle), 7287=Luft (außen) |
| `5.5295` | Funktion Temp.-Sensor T2 [4] | 7006=Inaktiv, 7283=Messwasser, 7284=Beckenwasser, 7285=Solartemperatur, 7286=Luft (Halle), 7287=Luft (außen) |
| `5.5296` | Funktion Temp.-Sensor T3 [5] | 7006=Inaktiv, 7283=Messwasser, 7284=Beckenwasser, 7285=Solartemperatur, 7286=Luft (Halle), 7287=Luft (außen) |
| `5.5297` | Menü-Login | 7005=Aktiv, 7006=Inaktiv |
| `5.5298` | IP-Konfiguration erlauben | 7003=Ja, 7004=Nein |
| `5.5299` | Stromausgang pH (current out ph) | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5300` | Stromausgang Redox (mV) | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5301` | Stromausgang Chlor | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5302` | Stromausgang Brom | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5303` | Stromausgang Temperatur T1 | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5304` | Stromausgang Temperatur T2 | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5305` | Stromausgang Temperatur T3 | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5306` | Stromausgang O2 (BayroSoft) | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5307` | Strombereich pH | 7143=0-20mA, 7144=4-20mA |
| `5.5308` | Strombereich Redox (mV) | 7143=0-20mA, 7144=4-20mA |
| `5.5309` | Strombereich Chlor | 7143=0-20mA, 7144=4-20mA |
| `5.5310` | Strombereich Brom | 7143=0-20mA, 7144=4-20mA |
| `5.5311` | Strombereich Temperatur T1 | 7143=0-20mA, 7144=4-20mA |
| `5.5312` | Strombereich Temperatur T2 | 7143=0-20mA, 7144=4-20mA |
| `5.5313` | Strombereich Temperatur T3 | 7143=0-20mA, 7144=4-20mA |
| `5.5314` | Strombereich O2 (BayroSoft) | 7143=0-20mA, 7144=4-20mA |
| `5.5315` | Blockierung durch Eingang (Ausgang 1) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5316` | Blockierung durch Ausgang (Ausgang 1) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5317` | Blockierung wenn… (Ausgang 1) [5.5317] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5318` | Blockierung wenn… (Ausgang 1) [5.5318] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5319` | Wochentage (4) (Ausgang 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5320` | Wochentage (5) (Ausgang 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5321` | Wochentage (6) (Ausgang 1) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5322` | Intervall-Betrieb (4) (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5323` | Intervall-Betrieb (5) (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5324` | Intervall-Betrieb (6) (Ausgang 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5325` | Blockierung bei 'Eco-Betrieb' (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5326` | Blockierung bei 'Normal-Betrieb' (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5327` | Blockierung bei 'Erhöhter Leistung' (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5328` | Blockierung durch Eingang (Ausgang 2) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5329` | Blockierung durch Ausgang (Ausgang 2) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5330` | Blockierung wenn… (Ausgang 2) [5.5330] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5331` | Blockierung wenn… (Ausgang 2) [5.5331] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5332` | Wochentage (4) (Ausgang 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5333` | Wochentage (5) (Ausgang 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5334` | Wochentage (6) (Ausgang 2) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5335` | Intervall-Betrieb (4) (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5336` | Intervall-Betrieb (5) (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5337` | Intervall-Betrieb (6) (Ausgang 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5338` | Blockierung bei 'Eco-Betrieb' (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5339` | Blockierung bei 'Normal-Betrieb' (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5340` | Blockierung bei 'Erhöhter Leistung' (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5341` | Blockierung durch Eingang (Ausgang 3) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5342` | Blockierung durch Ausgang (Ausgang 3) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5343` | Blockierung wenn… (Ausgang 3) [5.5343] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5344` | Blockierung wenn… (Ausgang 3) [5.5344] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5345` | Wochentage (4) (Ausgang 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5346` | Wochentage (5) (Ausgang 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5347` | Wochentage (6) (Ausgang 3) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5348` | Intervall-Betrieb (4) (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5349` | Intervall-Betrieb (5) (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5350` | Intervall-Betrieb (6) (Ausgang 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5351` | Blockierung bei 'Eco-Betrieb' (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5352` | Blockierung bei 'Normal-Betrieb' (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5353` | Blockierung bei 'Erhöhter Leistung' (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5354` | Blockierung durch Eingang (Ausgang 4) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5355` | Blockierung durch Ausgang (Ausgang 4) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5356` | Blockierung wenn… (Ausgang 4) [5.5356] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5357` | Blockierung wenn… (Ausgang 4) [5.5357] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5358` | Wochentage (4) (Ausgang 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5359` | Wochentage (5) (Ausgang 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5360` | Wochentage (6) (Ausgang 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5361` | Intervall-Betrieb (4) (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5362` | Intervall-Betrieb (5) (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5363` | Intervall-Betrieb (6) (Ausgang 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5364` | Blockierung bei 'Eco-Betrieb' (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5365` | Blockierung bei 'Normal-Betrieb' (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5366` | Blockierung bei 'Erhöhter Leistung' (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5367` | Fernzugriff Filterpumpe | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5368` | Fernzugriff Eco-Betrieb | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5369` | Fernzugriff Heizung | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5370` | Fernzugriff Solar | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5371` | Schnell-Schaltflächen im Mode-Menü (pump mode menu) | 7003=Ja, 7004=Nein |
| `5.5372` | Anzeige im Mode-Menü | 7003=Ja, 7004=Nein |
| `5.5373` | Schnell-Schaltflächen im Mode-Menü (heating mode menu) | 7003=Ja, 7004=Nein |
| `5.5374` | Schnell-Schaltflächen im Mode-Menü (solar mode menu) | 7003=Ja, 7004=Nein |
| `5.5375` | Dosierung bei 'Eco-Betrieb' | 7002=Aus, 7001=Ein, 7363=Auto |
| `5.5376` | Dosierung bei 'Erhöhter Leistung' | 7001=Ein, 7002=Aus |
| `5.5377` | Blockierung durch Eingang (heating blocking input) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5378` | Blockierung wenn… (heating blocking input state) | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5379` | Blockierung durch Eingang (solar blocking input) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5380` | Blockierung wenn… (solar blocking input state) | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5381` | Blockierung wenn Solar-Heizung aktiv | 7003=Ja, 7004=Nein |
| `5.5382` | Relais-Ausgang | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5383` | Wochentage (4) (eco day of week 4) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5384` | Wochentage (5) (eco day of week 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5385` | Wochentage (6) (eco day of week 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5386` | Gleichzeitige Dos. pH & Desinfektion | 7293=Freigeben, 7294=Sperren |
| `5.5387` | Externer Schalter 2 (Filterpumpe) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5388` | Typ des externen Schalters / Tasters 2 | 7217=Ein-/Ausschalter (IN), 7471=Anderer Relais-Ausgang |
| `5.5389` | Externer Schalter 2 ein | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5390` | Externer Schalter 2 aus | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5391` | Funktion des externen Tasters 2 | 7296=Aus / Normal, 7297=Aus/Eco/Normal/Hoch |
| `5.5392` | Externer Schalter 3 (Filterpumpe) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5393` | Typ des externen Schalters / Tasters 3 | 7217=Ein-/Ausschalter (IN), 7471=Anderer Relais-Ausgang |
| `5.5394` | Externer Schalter 3 ein | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5395` | Externer Schalter 3 aus | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5396` | Funktion des externen Tasters 3 | 7296=Aus / Normal, 7297=Aus/Eco/Normal/Hoch |
| `5.5397` | O2 Test-Menü anzeigen | 7005=Aktiv, 7006=Inaktiv |
| `5.5398` | Sicherheitshinweise anzeigen (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5399` | Sicherheitshinweise anzeigen (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5400` | Sicherheitshinweise anzeigen (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5401` | Sicherheitshinweise anzeigen (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5402` | Sicherheitshinweis Mode-Menü | 7003=Ja, 7004=Nein |
| `5.5403` | Temperatur-Eingang Außentemperatur (heating t antifreeze input) | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5404` | Temperatur-Eingang Außentemperatur (solar t antifreeze input) | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5405` | Update auf Software-Version | 7320=0.0.0 |
| `5.5406` | Ziel | 7321=Aktuelle Konfiguration, 7324=SD-Karte (Konfig.1), 7325=SD-Karte (Konfig.2), 7326=SD-Karte (Konfig.3), 7412=USB-Stick (Konfig.1), 7413=USB-Stick (Konfig.2), 7414=USB-Stick (Konfig.3) |
| `5.5407` | Quelle | 7321=Aktuelle Konfiguration, 7323=Backup-Konfiguration, 7324=SD-Karte (Konfig.1), 7325=SD-Karte (Konfig.2), 7326=SD-Karte (Konfig.3), 7412=USB-Stick (Konfig.1), 7413=USB-Stick (Konfig.2), 7414=USB-Stick (Konfig.3) |
| `5.5408` | Zu löschende System-Konfiguration | 7324=SD-Karte (Konfig.1), 7325=SD-Karte (Konfig.2), 7326=SD-Karte (Konfig.3), 7412=USB-Stick (Konfig.1), 7413=USB-Stick (Konfig.2), 7414=USB-Stick (Konfig.3) |
| `5.5409` | Intelligenten Dosier-Alarm verwenden | 7001=Ein, 7002=Aus |
| `5.5410` | Aktive e-mails | 7332=Kein Flow-Signal, 7331=Alarme |
| `5.5411` | Eingang für Temperatur-Anzeige | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5412` | Niveau-Eingang pH-Plus | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5413` | Niveau-Eingang Flockmatic | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5414` | Angezeigte Funktionen | 7335=Alle Funktionen anzeigen, 7337=pH, 7339=Cl, 7338=mV, 7341=T, 7346=OUT, 7356=Filterpumpe, 7358=Heizung, 7359=Solar, 7336=Sonstige |
| `5.5415` | Stromausgang pH (current out dos ph old) | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5416` | Stromausgang Desinfektion | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5417` | Skalierung Brom | 7007=Auto, 7008=Hand |
| `5.5418` | Akust. Signal bei Niveau-Warnung | 7005=Aktiv, 7006=Inaktiv |
| `5.5419` | Aktuelle Pflegemethode (type current) | 7131=PoolManager Cl, 7132=PoolManager Br, 7130=PoolManager O2 |
| `5.5420` | Ausgang [25] als Alarm-Relais | 7003=Ja, 7004=Nein |
| `5.5421` | Blockierung bei 'Filterpumpe aus' (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5422` | Blockierung bei 'Filterpumpe aus' (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5423` | Blockierung bei 'Filterpumpe aus' (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5424` | Blockierung bei 'Filterpumpe aus' (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5425` | Relais-Ausgang 'Stopp' | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5426` | Dauersignal / Impuls | 7388=Dauersignal, 7266=Steuer-Impulse |
| `5.5427` | Betriebsart Filterpumpe (pump eco normal high) | 7389=Eco-Betrieb, 7390=Normal-Betrieb, 7391=Erhöhte Leistung, 7392=Automatik-Betrieb, 7393=Aus |
| `5.5428` | Betriebsart Filterpumpe (pump eco normal) | 7389=Eco-Betrieb, 7390=Normal-Betrieb, 7392=Automatik-Betrieb, 7393=Aus |
| `5.5429` | Betriebsart Filterpumpe (pump eco high) | 7389=Eco-Betrieb, 7391=Erhöhte Leistung, 7392=Automatik-Betrieb, 7393=Aus |
| `5.5430` | Betriebsart Filterpumpe (pump normal high) | 7390=Normal-Betrieb, 7391=Erhöhte Leistung, 7392=Automatik-Betrieb, 7393=Aus |
| `5.5431` | Betriebsart Filterpumpe (pump eco) | 7389=Eco-Betrieb, 7392=Automatik-Betrieb, 7393=Aus |
| `5.5432` | Betriebsart Filterpumpe (pump normal) | 7390=Normal-Betrieb, 7392=Automatik-Betrieb, 7393=Aus |
| `5.5433` | Betriebsart (Ausgang 1) [5.5433] | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5434` | Betriebsart (Ausgang 2) [5.5434] | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5435` | Betriebsart (Ausgang 3) [5.5435] | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5436` | Betriebsart (Ausgang 4) [5.5436] | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5437` | Betriebsart Flockmatic (flock buttons) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5438` | Code für Menü Filterpumpe | 7003=Ja, 7004=Nein |
| `5.5439` | Schnell-Schaltflächen im Kontext-Menü (pump buttons in context menu) | 7003=Ja, 7004=Nein |
| `5.5440` | Sicherheitshinweise anzeigen (pump show popups) | 7003=Ja, 7004=Nein |
| `5.5441` | Code für Konfig. Menü (menu out1 code) | 7003=Ja, 7004=Nein |
| `5.5442` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5443` | Code für Konfig. Menü (menu out2 code) | 7003=Ja, 7004=Nein |
| `5.5444` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5445` | Code für Konfig. Menü (menu out3 code) | 7003=Ja, 7004=Nein |
| `5.5446` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.5447` | Code für Konfig. Menü (menu out4 code) | 7003=Ja, 7004=Nein |
| `5.5448` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.5449` | pH (mode menu show ph button) | 7003=Ja, 7004=Nein |
| `5.5450` | Cl (Chlor) (mode menu show cl button) | 7003=Ja, 7004=Nein |
| `5.5451` | Redox (mV) (mode menu show mv button) | 7003=Ja, 7004=Nein |
| `5.5452` | O2 (BayroSoft) (mode menu show o2 button) | 7003=Ja, 7004=Nein |
| `5.5453` | pH (ph context show button) | 7003=Ja, 7004=Nein |
| `5.5454` | Cl (Chlor) (cl context show button) | 7003=Ja, 7004=Nein |
| `5.5455` | Redox (mV) (mv context show button) | 7003=Ja, 7004=Nein |
| `5.5456` | O2 (BayroSoft) (o2 context show button) | 7003=Ja, 7004=Nein |
| `5.5457` | Schnell-Schaltflächen im Kontext-Menü (heating buttons in context menu) | 7003=Ja, 7004=Nein |
| `5.5458` | Schnell-Schaltflächen im Kontext-Menü (solar buttons in context menu) | 7003=Ja, 7004=Nein |
| `5.5459` | Flockmatic-Pumpe (flock mode menu) | 7003=Ja, 7004=Nein |
| `5.5460` | Flockmatic-Pumpe (flock buttons in context menu) | 7003=Ja, 7004=Nein |
| `5.5461` | Benutzer-Level für Kontext-Menüs | 7205=Gast (Level 0), 7206=Kunde (Level 1), 7207=Kunde (Level 2), 7208=Service (Level 3) |
| `5.5462` | Übertragungszyklus | 7006=Inaktiv, 7029=Täglich, 7429=Wöchentlich |
| `5.5463` | Sicherheit (Verschlüsselung) | 7430=Keine, 7431=SSL/TLS, 7432=StartTLS, 7486=VPN |
| `5.5464` | Betriebsart (Ausgang 4) [5.5464] | 7434=Ein (Heizung), 7433=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5465` | Whirlpool aufheizen (1) | 7003=Ja, 7004=Nein |
| `5.5466` | Whirlpool aufheizen (2) | 7003=Ja, 7004=Nein |
| `5.5467` | Whirlpool aufheizen (3) | 7003=Ja, 7004=Nein |
| `5.5468` | Whirlpool aufheizen (4) | 7003=Ja, 7004=Nein |
| `5.5469` | Whirlpool aufheizen (5) | 7003=Ja, 7004=Nein |
| `5.5470` | Whirlpool aufheizen (6) | 7003=Ja, 7004=Nein |
| `5.5471` | Externer Schalter heizt den Whirlpool auf | 7003=Ja, 7004=Nein |
| `5.5472` | Menü-Timer heizt den Whirlpool auf | 7003=Ja, 7004=Nein |
| `5.5473` | Betriebsart der Filterpumpe (Ausgang 4) | 7007=Auto, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5474` | Intelligenten Dosier-Alarm pH verwenden | 7003=Ja, 7004=Nein |
| `5.5475` | Intelligenten Dosier-Alarm mV verwenden | 7003=Ja, 7004=Nein |
| `5.5476` | Intelligenten Dosier-Alarm Cl verwenden | 7003=Ja, 7004=Nein |
| `5.5477` | Intelligenten Dosier-Alarm Br verwenden | 7003=Ja, 7004=Nein |
| `5.5478` | Webportal verwenden | 7005=Aktiv, 7006=Inaktiv |
| `5.5479` | Aktive Chlor-Anzeigen | 7456=Cl<sub>act</sub>, 7457=Cl<sub>tot</sub>, 7458=Cl<sub>comb</sub> |
| `5.5480` | Pumpe einschalten, falls aus (pump switch on if off 1) | 7003=Ja, 7004=Nein |
| `5.5481` | Pumpe einschalten, falls aus (pump switch on if off 2) | 7003=Ja, 7004=Nein |
| `5.5482` | Pumpe einschalten, falls aus (pump switch on if off 3) | 7003=Ja, 7004=Nein |
| `5.5483` | 2. Relais-Ausgang 'Heizen' | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5484` | Verwende (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5485` | Betriebsart (Ausgang 5) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5486` | Relais-Ausgang (5) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5487` | Verwendeter Schalt-Eingang (Ausgang 5) [5.5487] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5488` | Typ des externen Schalters / Tasters (Ausgang 5) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5489` | Externer Schalter ein (Ausgang 5) [5.5489] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5490` | Externer Schalter aus (Ausgang 5) [5.5490] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5491` | Funktion des externen Tasters (Ausgang 5) [5.5491] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5492` | Blockierung bei fehlendem Durchfluss (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5493` | Blockierung durch Eingang (Ausgang 5) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5494` | Blockierung wenn… (Ausgang 5) [5.5494] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5495` | Blockierung durch Ausgang (Ausgang 5) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5496` | Blockierung wenn… (Ausgang 5) [5.5496] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5497` | Blockierung bei 'Filterpumpe aus' (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5498` | Blockierung bei 'Eco-Betrieb' (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5499` | Blockierung bei 'Normal-Betrieb' (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5500` | Blockierung bei 'Erhöhter Leistung' (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5501` | Wochentage (1) (Ausgang 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5502` | Wochentage (2) (Ausgang 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5503` | Wochentage (3) (Ausgang 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5504` | Wochentage (4) (Ausgang 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5505` | Wochentage (5) (Ausgang 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5506` | Wochentage (6) (Ausgang 5) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5507` | Intervall-Betrieb (1) (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5508` | Intervall-Betrieb (2) (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5509` | Intervall-Betrieb (3) (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5510` | Intervall-Betrieb (4) (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5511` | Intervall-Betrieb (5) (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5512` | Intervall-Betrieb (6) (Ausgang 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5513` | Fernzugriff (Ausgang 5) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5514` | Schnell-Schaltflächen im Mode-Menü (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5515` | Sicherheitshinweise anzeigen (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5516` | Code für Konfig. Menü (menu out5 code) | 7003=Ja, 7004=Nein |
| `5.5517` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.5518` | Verwende (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5519` | Betriebsart (Ausgang 6) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5520` | Relais-Ausgang (6) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5521` | Verwendeter Schalt-Eingang (Ausgang 6) [5.5521] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5522` | Typ des externen Schalters / Tasters (Ausgang 6) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5523` | Externer Schalter ein (Ausgang 6) [5.5523] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5524` | Externer Schalter aus (Ausgang 6) [5.5524] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5525` | Funktion des externen Tasters (Ausgang 6) [5.5525] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5526` | Blockierung bei fehlendem Durchfluss (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5527` | Blockierung durch Eingang (Ausgang 6) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5528` | Blockierung wenn… (Ausgang 6) [5.5528] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5529` | Blockierung durch Ausgang (Ausgang 6) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5530` | Blockierung wenn… (Ausgang 6) [5.5530] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5531` | Blockierung bei 'Filterpumpe aus' (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5532` | Blockierung bei 'Eco-Betrieb' (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5533` | Blockierung bei 'Normal-Betrieb' (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5534` | Blockierung bei 'Erhöhter Leistung' (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5535` | Wochentage (1) (Ausgang 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5536` | Wochentage (2) (Ausgang 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5537` | Wochentage (3) (Ausgang 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5538` | Wochentage (4) (Ausgang 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5539` | Wochentage (5) (Ausgang 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5540` | Wochentage (6) (Ausgang 6) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5541` | Intervall-Betrieb (1) (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5542` | Intervall-Betrieb (2) (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5543` | Intervall-Betrieb (3) (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5544` | Intervall-Betrieb (4) (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5545` | Intervall-Betrieb (5) (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5546` | Intervall-Betrieb (6) (Ausgang 6) | 7005=Aktiv, 7006=Inaktiv |
| `5.5547` | Fernzugriff (Ausgang 6) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5548` | Schnell-Schaltflächen im Mode-Menü (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5549` | Sicherheitshinweise anzeigen (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5550` | Code für Konfig. Menü (menu out6 code) | 7003=Ja, 7004=Nein |
| `5.5551` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5552` | Verwende (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5553` | Betriebsart (Ausgang 7) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5554` | Relais-Ausgang (7) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5555` | Verwendeter Schalt-Eingang (Ausgang 7) [5.5555] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5556` | Typ des externen Schalters / Tasters (Ausgang 7) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5557` | Externer Schalter ein (Ausgang 7) [5.5557] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5558` | Externer Schalter aus (Ausgang 7) [5.5558] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5559` | Funktion des externen Tasters (Ausgang 7) [5.5559] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5560` | Blockierung bei fehlendem Durchfluss (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5561` | Blockierung durch Eingang (Ausgang 7) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5562` | Blockierung wenn… (Ausgang 7) [5.5562] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5563` | Blockierung durch Ausgang (Ausgang 7) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5564` | Blockierung wenn… (Ausgang 7) [5.5564] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5565` | Blockierung bei 'Filterpumpe aus' (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5566` | Blockierung bei 'Eco-Betrieb' (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5567` | Blockierung bei 'Normal-Betrieb' (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5568` | Blockierung bei 'Erhöhter Leistung' (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5569` | Wochentage (1) (Ausgang 7) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5570` | Wochentage (2) (Ausgang 7) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5571` | Wochentage (3) (Ausgang 7) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5572` | Wochentage (4) (Ausgang 7) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5573` | Wochentage (5) (Ausgang 7) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5574` | Wochentage (6) (Ausgang 7) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5575` | Intervall-Betrieb (1) (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5576` | Intervall-Betrieb (2) (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5577` | Intervall-Betrieb (3) (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5578` | Intervall-Betrieb (4) (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5579` | Intervall-Betrieb (5) (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5580` | Intervall-Betrieb (6) (Ausgang 7) | 7005=Aktiv, 7006=Inaktiv |
| `5.5581` | Fernzugriff (Ausgang 7) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5582` | Schnell-Schaltflächen im Mode-Menü (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5583` | Sicherheitshinweise anzeigen (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5584` | Code für Konfig. Menü (menu out7 code) | 7003=Ja, 7004=Nein |
| `5.5585` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.5586` | Verwende (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5587` | Betriebsart (Ausgang 8) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5588` | Relais-Ausgang (8) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5589` | Verwendeter Schalt-Eingang (Ausgang 8) [5.5589] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5590` | Typ des externen Schalters / Tasters (Ausgang 8) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5591` | Externer Schalter ein (Ausgang 8) [5.5591] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5592` | Externer Schalter aus (Ausgang 8) [5.5592] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5593` | Funktion des externen Tasters (Ausgang 8) [5.5593] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5594` | Blockierung bei fehlendem Durchfluss (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5595` | Blockierung durch Eingang (Ausgang 8) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5596` | Blockierung wenn… (Ausgang 8) [5.5596] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5597` | Blockierung durch Ausgang (Ausgang 8) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5598` | Blockierung wenn… (Ausgang 8) [5.5598] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5599` | Blockierung bei 'Filterpumpe aus' (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5600` | Blockierung bei 'Eco-Betrieb' (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5601` | Blockierung bei 'Normal-Betrieb' (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5602` | Blockierung bei 'Erhöhter Leistung' (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5603` | Wochentage (1) (Ausgang 8) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5604` | Wochentage (2) (Ausgang 8) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5605` | Wochentage (3) (Ausgang 8) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5606` | Wochentage (4) (Ausgang 8) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5607` | Wochentage (5) (Ausgang 8) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5608` | Wochentage (6) (Ausgang 8) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5609` | Intervall-Betrieb (1) (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5610` | Intervall-Betrieb (2) (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5611` | Intervall-Betrieb (3) (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5612` | Intervall-Betrieb (4) (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5613` | Intervall-Betrieb (5) (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5614` | Intervall-Betrieb (6) (Ausgang 8) | 7005=Aktiv, 7006=Inaktiv |
| `5.5615` | Fernzugriff (Ausgang 8) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5616` | Schnell-Schaltflächen im Mode-Menü (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5617` | Sicherheitshinweise anzeigen (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5618` | Code für Konfig. Menü (menu out8 code) | 7003=Ja, 7004=Nein |
| `5.5619` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.5620` | Verwende (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5621` | Betriebsart (Ausgang 9) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5622` | Relais-Ausgang (9) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5623` | Verwendeter Schalt-Eingang (Ausgang 9) [5.5623] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5624` | Typ des externen Schalters / Tasters (Ausgang 9) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5625` | Externer Schalter ein (Ausgang 9) [5.5625] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5626` | Externer Schalter aus (Ausgang 9) [5.5626] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5627` | Funktion des externen Tasters (Ausgang 9) [5.5627] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5628` | Blockierung bei fehlendem Durchfluss (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5629` | Blockierung durch Eingang (Ausgang 9) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5630` | Blockierung wenn… (Ausgang 9) [5.5630] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5631` | Blockierung durch Ausgang (Ausgang 9) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5632` | Blockierung wenn… (Ausgang 9) [5.5632] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5633` | Blockierung bei 'Filterpumpe aus' (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5634` | Blockierung bei 'Eco-Betrieb' (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5635` | Blockierung bei 'Normal-Betrieb' (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5636` | Blockierung bei 'Erhöhter Leistung' (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5637` | Wochentage (1) (Ausgang 9) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5638` | Wochentage (2) (Ausgang 9) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5639` | Wochentage (3) (Ausgang 9) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5640` | Wochentage (4) (Ausgang 9) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5641` | Wochentage (5) (Ausgang 9) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5642` | Wochentage (6) (Ausgang 9) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5643` | Intervall-Betrieb (1) (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5644` | Intervall-Betrieb (2) (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5645` | Intervall-Betrieb (3) (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5646` | Intervall-Betrieb (4) (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5647` | Intervall-Betrieb (5) (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5648` | Intervall-Betrieb (6) (Ausgang 9) | 7005=Aktiv, 7006=Inaktiv |
| `5.5649` | Fernzugriff (Ausgang 9) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5650` | Schnell-Schaltflächen im Mode-Menü (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5651` | Sicherheitshinweise anzeigen (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5652` | Code für Konfig. Menü (menu out9 code) | 7003=Ja, 7004=Nein |
| `5.5653` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.5654` | Verwende (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5655` | Betriebsart (Ausgang 10) | 7408=Ein, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5656` | Relais-Ausgang (10) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5657` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5657] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5658` | Typ des externen Schalters / Tasters (Ausgang 10) | 7217=Ein-/Ausschalter (IN), 7218=Taster (IN) |
| `5.5659` | Externer Schalter ein (Ausgang 10) [5.5659] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5660` | Externer Schalter aus (Ausgang 10) [5.5660] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5661` | Funktion des externen Tasters (Ausgang 10) [5.5661] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5662` | Blockierung bei fehlendem Durchfluss (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5663` | Blockierung durch Eingang (Ausgang 10) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5664` | Blockierung wenn… (Ausgang 10) [5.5664] | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5665` | Blockierung durch Ausgang (Ausgang 10) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5666` | Blockierung wenn… (Ausgang 10) [5.5666] | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5667` | Blockierung bei 'Filterpumpe aus' (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5668` | Blockierung bei 'Eco-Betrieb' (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5669` | Blockierung bei 'Normal-Betrieb' (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5670` | Blockierung bei 'Erhöhter Leistung' (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5671` | Wochentage (1) (Ausgang 10) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5672` | Wochentage (2) (Ausgang 10) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5673` | Wochentage (3) (Ausgang 10) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5674` | Wochentage (4) (Ausgang 10) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5675` | Wochentage (5) (Ausgang 10) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5676` | Wochentage (6) (Ausgang 10) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5677` | Intervall-Betrieb (1) (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5678` | Intervall-Betrieb (2) (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5679` | Intervall-Betrieb (3) (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5680` | Intervall-Betrieb (4) (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5681` | Intervall-Betrieb (5) (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5682` | Intervall-Betrieb (6) (Ausgang 10) | 7005=Aktiv, 7006=Inaktiv |
| `5.5683` | Fernzugriff (Ausgang 10) | 7006=Inaktiv, 7268=Lokales Netzwerk, 7269=Lokales Netzwerk & Web |
| `5.5684` | Schnell-Schaltflächen im Mode-Menü (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5685` | Sicherheitshinweise anzeigen (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5686` | Code für Konfig. Menü (menu out10 code) | 7003=Ja, 7004=Nein |
| `5.5687` | Schnell-Schaltflächen im Kontext-Menü (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.5688` | Verwende Rückspülung | 7005=Aktiv, 7006=Inaktiv |
| `5.5689` | Betriebsart (backwash buttons 4) | 7497=7497, 7498=7498, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5690` | Relais-Ausgang Rückspülen | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5691` | Relais-Ausgang Klarspülen (optional) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5692` | Betriebsart Filterpumpe Rückspülen | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.5693` | Betriebsart Filterpumpe Klarspülen | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.5694` | Wochentag(e) | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.5695` | Zyklus für automatische Rückspülung | 7467=Jede Woche, 7468=Alle 2 Wochen, 7469=Alle 3 Wochen |
| `5.5696` | Heizung schaltet Filterpumpe ein | 7003=Ja, 7004=Nein |
| `5.5697` | Betriebsart Filterpumpe bei Heizungsbetrieb | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.5698` | Solar schaltet Filterpumpe ein | 7003=Ja, 7004=Nein |
| `5.5699` | Betriebsart Filterpumpe bei Solarbetrieb | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.5700` | 2. Relais-Ausgang (6) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5701` | Dosierung blockieren durch Ausgang (Ausgang 6) | 7003=Ja, 7004=Nein |
| `5.5702` | Dosierung blockieren wenn Ausgang... (Ausgang 6) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5703` | Reaktion bei Temperatur-Überschreitung | 7470=Keine Reaktion, 7232=Ausgang EIN, 7233=Ausgang AUS |
| `5.5704` | Reaktion bei Temperatur-Unterschreitung | 7470=Keine Reaktion, 7232=Ausgang EIN, 7233=Ausgang AUS |
| `5.5705` | Stromausgang Dos. pH- | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5706` | Stromausgang Dos. mV | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5707` | Stromausgang Dos. Cl | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5708` | Stromausgang Dos. pH+ | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5709` | Login per URL erlauben (url login active 1) | 7005=Aktiv, 7006=Inaktiv |
| `5.5710` | Login per URL erlauben (url login active 2) | 7005=Aktiv, 7006=Inaktiv |
| `5.5711` | Login per URL erlauben (url login active 3) | 7005=Aktiv, 7006=Inaktiv |
| `5.5712` | Login per URL erlauben (url login active 4) | 7005=Aktiv, 7006=Inaktiv |
| `5.5713` | Login per URL erlauben (url login active 5) | 7005=Aktiv, 7006=Inaktiv |
| `5.5714` | Whirlpool blockiert Dosierung | 7003=Ja, 7004=Nein |
| `5.5715` | Blockierung bei fehlendem Durchfluss (heating flow blocking) | 7003=Ja, 7004=Nein |
| `5.5716` | Blockierung bei fehlendem Durchfluss (solar flow blocking) | 7003=Ja, 7004=Nein |
| `5.5717` | Anderer Ausgang (pump switch1 output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5718` | Anderer Ausgang (pump switch2 output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5719` | Anderer Ausgang (pump switch3 output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5720` | Typ des externen Schalters / Tasters 4 | 7217=Ein-/Ausschalter (IN), 7471=Anderer Relais-Ausgang |
| `5.5721` | Externer Schalter 4 (Filterpumpe) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5722` | Anderer Ausgang (pump switch4 output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5723` | Funktion des externen Tasters 4 | 7296=Aus / Normal, 7297=Aus/Eco/Normal/Hoch |
| `5.5724` | Externer Schalter 4 ein | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5725` | Externer Schalter 4 aus | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5726` | Pumpe einschalten, falls aus (pump switch on if off 4) | 7003=Ja, 7004=Nein |
| `5.5727` | Typ des externen Schalters / Tasters 5 | 7217=Ein-/Ausschalter (IN), 7471=Anderer Relais-Ausgang |
| `5.5728` | Externer Schalter 5 (Filterpumpe) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5729` | Anderer Ausgang (pump switch5 output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5730` | Funktion des externen Tasters 5 | 7296=Aus / Normal, 7297=Aus/Eco/Normal/Hoch |
| `5.5731` | Externer Schalter 5 ein | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5732` | Externer Schalter 5 aus | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5733` | Pumpe einschalten, falls aus (pump switch on if off 5) | 7003=Ja, 7004=Nein |
| `5.5734` | Typ des externen Schalters / Tasters 6 | 7217=Ein-/Ausschalter (IN), 7471=Anderer Relais-Ausgang |
| `5.5735` | Externer Schalter 6 (Filterpumpe) | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5736` | Anderer Ausgang (pump switch6 output) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5737` | Funktion des externen Tasters 6 | 7296=Aus / Normal, 7297=Aus/Eco/Normal/Hoch |
| `5.5738` | Externer Schalter 6 ein | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5739` | Externer Schalter 6 aus | 7295=Filterpumpe AUTO, 7239=Filterpumpe aus, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5740` | Pumpe einschalten, falls aus (pump switch on if off 6) | 7003=Ja, 7004=Nein |
| `5.5741` | Verwendetes Produkt | 7475=Bayrosoft (30% H2O2), 7476=Bayrosoft Light (<12% H2O2) |
| `5.5742` | Störungsfilter für T1 aktivieren | 7003=Ja, 7004=Nein |
| `5.5743` | Störungsfilter für T2 aktivieren | 7003=Ja, 7004=Nein |
| `5.5744` | Störungsfilter für T3 aktivieren | 7003=Ja, 7004=Nein |
| `5.5745` | Kontakt-Typ (Ausgang 1) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5746` | Kontakt-Typ (Ausgang 2) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5747` | Kontakt-Typ (Ausgang 3) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5748` | Kontakt-Typ (Ausgang 4) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5749` | Kontakt-Typ (Ausgang 5) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5750` | Kontakt-Typ (Ausgang 6) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5751` | Kontakt-Typ (Ausgang 7) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5752` | Kontakt-Typ (Ausgang 8) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5753` | Kontakt-Typ (Ausgang 9) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5754` | Kontakt-Typ (Ausgang 10) | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5755` | Kontakt-Typ Filterpumpe | 7477=Dauerkontakt, 7478=Schaltimpuls (1s) |
| `5.5756` | Oberer Alarm mV blockiert Cl-Dosieung | 7003=Ja, 7004=Nein |
| `5.5757` | Stromausgang Gesamtchlor | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5758` | Stromausgang gebundenes Chlor | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5759` | Programm-Typ (Ausgang 1) [5.5759] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5764` | Anderer Ausgang (Ausgang 1) [5.5764] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5765` | Anderer Ausgang EIN => (Ausgang 1) [5.5765] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5766` | Anderer Ausgang AUS => (Ausgang 1) [5.5766] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5767` | Programm-Typ (Ausgang 1) [5.5767] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5768` | Verwendeter Schalt-Eingang (Ausgang 1) [5.5768] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5769` | Externer Schalter ein (Ausgang 1) [5.5769] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5770` | Externer Schalter aus (Ausgang 1) [5.5770] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5771` | Funktion des externen Tasters (Ausgang 1) [5.5771] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5772` | Anderer Ausgang (Ausgang 1) [5.5772] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5773` | Anderer Ausgang EIN => (Ausgang 1) [5.5773] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5774` | Anderer Ausgang AUS => (Ausgang 1) [5.5774] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5775` | Programm-Typ (Ausgang 1) [5.5775] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5776` | Verwendeter Schalt-Eingang (Ausgang 1) [5.5776] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5777` | Externer Schalter ein (Ausgang 1) [5.5777] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5778` | Externer Schalter aus (Ausgang 1) [5.5778] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5779` | Funktion des externen Tasters (Ausgang 1) [5.5779] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5780` | Anderer Ausgang (Ausgang 1) [5.5780] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5781` | Anderer Ausgang EIN => (Ausgang 1) [5.5781] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5782` | Anderer Ausgang AUS => (Ausgang 1) [5.5782] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5783` | Programm-Typ (Ausgang 2) [5.5783] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5784` | Anderer Ausgang (Ausgang 2) [5.5784] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5785` | Anderer Ausgang EIN => (Ausgang 2) [5.5785] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5786` | Anderer Ausgang AUS => (Ausgang 2) [5.5786] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5787` | Programm-Typ (Ausgang 3) [5.5787] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5788` | Anderer Ausgang (Ausgang 3) [5.5788] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5789` | Anderer Ausgang EIN => (Ausgang 3) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5790` | Anderer Ausgang AUS => (Ausgang 3) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5791` | Programm-Typ (Ausgang 4) [5.5791] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5792` | Anderer Ausgang (Ausgang 4) [5.5792] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5793` | Anderer Ausgang EIN => (Ausgang 4) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5794` | Anderer Ausgang AUS => (Ausgang 4) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5795` | Programm-Typ (Ausgang 5) [5.5795] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5796` | Anderer Ausgang (Ausgang 5) [5.5796] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5797` | Anderer Ausgang EIN => (Ausgang 5) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5798` | Anderer Ausgang AUS => (Ausgang 5) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5799` | Programm-Typ (Ausgang 6) [5.5799] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5800` | Anderer Ausgang (Ausgang 6) [5.5800] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5801` | Anderer Ausgang EIN => (Ausgang 6) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5802` | Anderer Ausgang AUS => (Ausgang 6) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5803` | Programm-Typ (Ausgang 7) [5.5803] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5804` | Anderer Ausgang (Ausgang 7) [5.5804] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5805` | Anderer Ausgang EIN => (Ausgang 7) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5806` | Anderer Ausgang AUS => (Ausgang 7) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5807` | Programm-Typ (Ausgang 8) [5.5807] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5808` | Anderer Ausgang (Ausgang 8) [5.5808] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5809` | Anderer Ausgang EIN => (Ausgang 8) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5810` | Anderer Ausgang AUS => (Ausgang 8) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5811` | Programm-Typ (Ausgang 9) [5.5811] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5812` | Anderer Ausgang (Ausgang 9) [5.5812] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5813` | Anderer Ausgang EIN => (Ausgang 9) | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5814` | Anderer Ausgang AUS => (Ausgang 9) | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5815` | Programm-Typ (Ausgang 10) [5.5815] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5816` | Anderer Ausgang (Ausgang 10) [5.5816] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5817` | Anderer Ausgang EIN => (Ausgang 10) [5.5817] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5818` | Anderer Ausgang AUS => (Ausgang 10) [5.5818] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5819` | Niveau invertiert (leer=geschlossen) | 7003=Ja, 7004=Nein |
| `5.5820` | Schaltausgang für Nachspeisung | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5821` | Dosierung bei Nachspeisung blockieren | 7003=Ja, 7004=Nein |
| `5.5822` | Betriebsart der Filterpumpe (btc overflow pump mode) | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.5823` | Verwende Schwallwasserbehältersteuerung | 7005=Aktiv, 7006=Inaktiv |
| `5.5824` | Verwende Nachspeisung | 7005=Aktiv, 7006=Inaktiv |
| `5.5825` | Verwende Trockenlaufschutz | 7005=Aktiv, 7006=Inaktiv |
| `5.5826` | Verwende Überlaufschutz | 7005=Aktiv, 7006=Inaktiv |
| `5.5827` | E-Mails senden | 7485=über das Webportal, 7484=über eigenes Konto |
| `5.5828` | Webportal E-Mail Sicherheit (Verschlüsselung) | 7430=Keine, 7431=SSL/TLS, 7432=StartTLS, 7486=VPN |
| `5.5829` | Verwendetes pH-Minus Produkt | 7487=Domestic (14,9%), 7488=Professional (45%) |
| `5.5830` | Stromausgang µA Signal Cl | 7238=Keiner, 7245=Stromausgang 1.1, 7246=Stromausgang 1.2, 7247=Stromausgang 1.3, 7248=Stromausgang 1.4, 7380=Stromausgang 2.1, 7381=Stromausgang 2.2, 7382=Stromausgang 2.3, 7383=Stromausgang 2.4 |
| `5.5831` | Beckentyp | 7489=Skimmerbecken, 7490=Überlaufbecken |
| `5.5832` | Rückspülung auslösen über Eingang | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9], 7473=IN-Cl: Niveau Desinf.(BNC), 7474=IN-pH: Niveau pH (BNC) |
| `5.5833` | Rückspülung auslösen, wenn Eingang | 7001=Ein, 7002=Aus |
| `5.5834` | Beckenbetriebsart während Rückspülung | 7493=Bodenablauf, 7492=Rinne (Skimmer) |
| `5.5835` | Rückspülung bei hohem Behälter-Füllstand | 7003=Ja, 7004=Nein |
| `5.5836` | Betriebsart Rückspülung | 7427=Automatik-Betrieb, 7407=Aus |
| `5.5837` | Betriebsart (1: Manuelles Rückspülen) | 7497=7497, 7427=Automatik-Betrieb, 7407=Aus |
| `5.5838` | Schaltfunktion für Rinnenbetrieb | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5839` | Zwangs-Rinnenbetrieb im Überlaufschutz | 7003=Ja, 7004=Nein |
| `5.5840` | Schaltfunktion für Bodenablauf | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5841` | Schaltzustand für Bodenablauf | 7001=Ein, 7002=Aus |
| `5.5842` | Behälter vor Rückspülung füllen | 7003=Ja, 7004=Nein |
| `5.5843` | Temperatur-Eingang für Frostschutz | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5844` | Betriebsart für Frostschutz | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.5845` | Meldung bei Wechsel AUS => EIN (in1 mail if on) | 7003=Ja, 7004=Nein |
| `5.5846` | Meldung bei Wechsel EIN => AUS (in1 mail if off) | 7003=Ja, 7004=Nein |
| `5.5847` | Meldung bei Wechsel AUS => EIN (in2 mail if on) | 7003=Ja, 7004=Nein |
| `5.5848` | Meldung bei Wechsel EIN => AUS (in2 mail if off) | 7003=Ja, 7004=Nein |
| `5.5849` | Meldung bei Wechsel AUS => EIN (in3 mail if on) | 7003=Ja, 7004=Nein |
| `5.5850` | Meldung bei Wechsel EIN => AUS (in3 mail if off) | 7003=Ja, 7004=Nein |
| `5.5851` | Meldung bei Wechsel AUS => EIN (in4 mail if on) | 7003=Ja, 7004=Nein |
| `5.5852` | Meldung bei Wechsel EIN => AUS (in4 mail if off) | 7003=Ja, 7004=Nein |
| `5.5853` | Dosierung blockieren durch Eingang (in1 block dosing) | 7003=Ja, 7004=Nein |
| `5.5854` | Dosierung blockieren wenn Eingang... (in1 block dosing state) | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5855` | Dosierung blockieren durch Eingang (in2 block dosing) | 7003=Ja, 7004=Nein |
| `5.5856` | Dosierung blockieren wenn Eingang... (in2 block dosing state) | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5857` | Dosierung blockieren durch Eingang (in3 block dosing) | 7003=Ja, 7004=Nein |
| `5.5858` | Dosierung blockieren wenn Eingang... (in3 block dosing state) | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5859` | Dosierung blockieren durch Eingang (in4 block dosing) | 7003=Ja, 7004=Nein |
| `5.5860` | Dosierung blockieren wenn Eingang... (in4 block dosing state) | 7289=Eingang GESCHLOSSEN, 7288=Eingang OFFEN |
| `5.5861` | Temperatureingang für Messwert (Ausgang 1) [5.5861] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5862` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 1) [5.5862] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5863` | Temperatureingang für Grenzwert (Ausgang 1) [5.5863] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5864` | Messwert < Grenzwert (Ausgang 1) [5.5864] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5865` | Messwert ≥ Grenzwert (Ausgang 1) [5.5865] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5866` | Verknüpfte Schaltfunktion (Ausgang 1) [5.5866] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5867` | Verknüpfte Funktion EIN => (Ausgang 1) [5.5867] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5868` | Verknüpfte Funktion AUS => (Ausgang 1) [5.5868] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5869` | Temperatureingang für Messwert (Ausgang 1) [5.5869] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5870` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 1) [5.5870] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5871` | Temperatureingang für Grenzwert (Ausgang 1) [5.5871] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5872` | Messwert < Grenzwert (Ausgang 1) [5.5872] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5873` | Messwert ≥ Grenzwert (Ausgang 1) [5.5873] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5874` | Verknüpfte Schaltfunktion (Ausgang 1) [5.5874] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5875` | Verknüpfte Funktion EIN => (Ausgang 1) [5.5875] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5876` | Verknüpfte Funktion AUS => (Ausgang 1) [5.5876] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5877` | Temperatureingang für Messwert (Ausgang 1) [5.5877] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5878` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 1) [5.5878] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5879` | Temperatureingang für Grenzwert (Ausgang 1) [5.5879] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5880` | Messwert < Grenzwert (Ausgang 1) [5.5880] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5881` | Messwert ≥ Grenzwert (Ausgang 1) [5.5881] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5882` | Verknüpfte Schaltfunktion (Ausgang 1) [5.5882] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5883` | Verknüpfte Funktion EIN => (Ausgang 1) [5.5883] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5884` | Verknüpfte Funktion AUS => (Ausgang 1) [5.5884] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5885` | Temperatureingang für Messwert (Ausgang 2) [5.5885] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5886` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 2) [5.5886] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5887` | Temperatureingang für Grenzwert (Ausgang 2) [5.5887] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5888` | Messwert < Grenzwert (Ausgang 2) [5.5888] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5889` | Messwert ≥ Grenzwert (Ausgang 2) [5.5889] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5890` | Verknüpfte Schaltfunktion (Ausgang 2) [5.5890] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5891` | Verknüpfte Funktion EIN => (Ausgang 2) [5.5891] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5892` | Verknüpfte Funktion AUS => (Ausgang 2) [5.5892] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5893` | Temperatureingang für Messwert (Ausgang 2) [5.5893] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5894` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 2) [5.5894] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5895` | Temperatureingang für Grenzwert (Ausgang 2) [5.5895] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5896` | Messwert < Grenzwert (Ausgang 2) [5.5896] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5897` | Messwert ≥ Grenzwert (Ausgang 2) [5.5897] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5898` | Verknüpfte Schaltfunktion (Ausgang 2) [5.5898] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5899` | Verknüpfte Funktion EIN => (Ausgang 2) [5.5899] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5900` | Verknüpfte Funktion AUS => (Ausgang 2) [5.5900] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5901` | Temperatureingang für Messwert (Ausgang 2) [5.5901] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5902` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 2) [5.5902] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5903` | Temperatureingang für Grenzwert (Ausgang 2) [5.5903] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5904` | Messwert < Grenzwert (Ausgang 2) [5.5904] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5905` | Messwert ≥ Grenzwert (Ausgang 2) [5.5905] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5906` | Verknüpfte Schaltfunktion (Ausgang 2) [5.5906] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5907` | Verknüpfte Funktion EIN => (Ausgang 2) [5.5907] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5908` | Verknüpfte Funktion AUS => (Ausgang 2) [5.5908] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5909` | Programm-Typ (Ausgang 2) [5.5909] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5910` | Verwendeter Schalt-Eingang (Ausgang 2) [5.5910] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5911` | Externer Schalter ein (Ausgang 2) [5.5911] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5912` | Externer Schalter aus (Ausgang 2) [5.5912] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5913` | Funktion des externen Tasters (Ausgang 2) [5.5913] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5914` | Anderer Ausgang (Ausgang 2) [5.5914] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5915` | Anderer Ausgang EIN => (Ausgang 2) [5.5915] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5916` | Anderer Ausgang AUS => (Ausgang 2) [5.5916] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5917` | Programm-Typ (Ausgang 2) [5.5917] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5918` | Verwendeter Schalt-Eingang (Ausgang 2) [5.5918] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5919` | Externer Schalter ein (Ausgang 2) [5.5919] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5920` | Externer Schalter aus (Ausgang 2) [5.5920] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5921` | Funktion des externen Tasters (Ausgang 2) [5.5921] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5922` | Anderer Ausgang (Ausgang 2) [5.5922] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5923` | Anderer Ausgang EIN => (Ausgang 2) [5.5923] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5924` | Anderer Ausgang AUS => (Ausgang 2) [5.5924] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5925` | Dosierung blockieren durch Ausgang (Ausgang 1) | 7003=Ja, 7004=Nein |
| `5.5926` | Dosierung blockieren wenn Ausgang... (Ausgang 1) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5927` | Dosierung blockieren durch Ausgang (Ausgang 2) | 7003=Ja, 7004=Nein |
| `5.5928` | Dosierung blockieren wenn Ausgang... (Ausgang 2) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.5929` | Abhängigkeit von der Filterpumpe | 7005=Aktiv, 7006=Inaktiv |
| `5.5930` | Flow-Alarm wenn Filterpumpe AUS | 7003=Ja, 7004=Nein |
| `5.5931` | Flow-Alarm wenn Filterpumpe ECO | 7003=Ja, 7004=Nein |
| `5.5932` | Flow-Alarm wenn Filterpumpe NORMAL | 7003=Ja, 7004=Nein |
| `5.5933` | Flow-Alarm wenn Filterpumpe ERHÖHT | 7003=Ja, 7004=Nein |
| `5.5934` | Meldung auslösen… (in1 msg) | 7006=Inaktiv, 7514=…wenn Eingang EIN, 7515=…wenn Eingang AUS |
| `5.5935` | Meldung auslösen… (in2 msg) | 7006=Inaktiv, 7514=…wenn Eingang EIN, 7515=…wenn Eingang AUS |
| `5.5936` | Meldung auslösen… (in3 msg) | 7006=Inaktiv, 7514=…wenn Eingang EIN, 7515=…wenn Eingang AUS |
| `5.5937` | Meldung auslösen… (in4 msg) | 7006=Inaktiv, 7514=…wenn Eingang EIN, 7515=…wenn Eingang AUS |
| `5.5938` | Relais-Ausgang Kompressor (optional) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5939` | Relais-Ausgang Pool Entleeren (optional) | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5940` | Betriebsart der Filterpumpe (overheating pump mode) | 7007=Auto, 7240=Normal-Betrieb, 7241=Eco-Betrieb, 7242=Erhöhte Leistung |
| `5.5941` | Temperatureingang für Messwert (Ausgang 10) [5.5941] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5942` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5942] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5943` | Temperatureingang für Grenzwert (Ausgang 10) [5.5943] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5944` | Messwert < Grenzwert (Ausgang 10) [5.5944] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5945` | Messwert ≥ Grenzwert (Ausgang 10) [5.5945] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5946` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5946] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5947` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5947] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5948` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5948] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5949` | Programm-Typ (Ausgang 10) [5.5949] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5950` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5950] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5951` | Externer Schalter ein (Ausgang 10) [5.5951] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5952` | Externer Schalter aus (Ausgang 10) [5.5952] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5953` | Funktion des externen Tasters (Ausgang 10) [5.5953] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5954` | Anderer Ausgang (Ausgang 10) [5.5954] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5955` | Anderer Ausgang EIN => (Ausgang 10) [5.5955] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5956` | Anderer Ausgang AUS => (Ausgang 10) [5.5956] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5957` | Temperatureingang für Messwert (Ausgang 10) [5.5957] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5958` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5958] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5959` | Temperatureingang für Grenzwert (Ausgang 10) [5.5959] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5960` | Messwert < Grenzwert (Ausgang 10) [5.5960] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5961` | Messwert ≥ Grenzwert (Ausgang 10) [5.5961] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5962` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5962] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5963` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5963] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5964` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5964] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5965` | Programm-Typ (Ausgang 10) [5.5965] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5966` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5966] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5967` | Externer Schalter ein (Ausgang 10) [5.5967] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5968` | Externer Schalter aus (Ausgang 10) [5.5968] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5969` | Funktion des externen Tasters (Ausgang 10) [5.5969] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5970` | Anderer Ausgang (Ausgang 10) [5.5970] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5971` | Anderer Ausgang EIN => (Ausgang 10) [5.5971] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5972` | Anderer Ausgang AUS => (Ausgang 10) [5.5972] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5973` | Temperatureingang für Messwert (Ausgang 10) [5.5973] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5974` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5974] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5975` | Temperatureingang für Grenzwert (Ausgang 10) [5.5975] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5976` | Messwert < Grenzwert (Ausgang 10) [5.5976] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5977` | Messwert ≥ Grenzwert (Ausgang 10) [5.5977] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5978` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5978] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5979` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5979] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5980` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5980] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5981` | Programm-Typ (Ausgang 10) [5.5981] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.5982` | Verwendeter Schalt-Eingang (Ausgang 10) [5.5982] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.5983` | Externer Schalter ein (Ausgang 10) [5.5983] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5984` | Externer Schalter aus (Ausgang 10) [5.5984] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5985` | Funktion des externen Tasters (Ausgang 10) [5.5985] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.5986` | Anderer Ausgang (Ausgang 10) [5.5986] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.5987` | Anderer Ausgang EIN => (Ausgang 10) [5.5987] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5988` | Anderer Ausgang AUS => (Ausgang 10) [5.5988] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.5989` | Temperatureingang für Messwert (Ausgang 10) [5.5989] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5990` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.5990] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.5991` | Temperatureingang für Grenzwert (Ausgang 10) [5.5991] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.5992` | Messwert < Grenzwert (Ausgang 10) [5.5992] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5993` | Messwert ≥ Grenzwert (Ausgang 10) [5.5993] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5994` | Verknüpfte Schaltfunktion (Ausgang 10) [5.5994] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.5995` | Verknüpfte Funktion EIN => (Ausgang 10) [5.5995] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.5996` | Verknüpfte Funktion AUS => (Ausgang 10) [5.5996] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.21999` | Programm-Typ (Ausgang 10) [5.21999] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22000` | Verwendeter Schalt-Eingang (Ausgang 10) [5.22000] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22001` | Externer Schalter ein (Ausgang 10) [5.22001] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22002` | Externer Schalter aus (Ausgang 10) [5.22002] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22003` | Funktion des externen Tasters (Ausgang 10) [5.22003] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22004` | Anderer Ausgang (Ausgang 10) [5.22004] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22005` | Anderer Ausgang EIN => (Ausgang 10) [5.22005] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22006` | Anderer Ausgang AUS => (Ausgang 10) [5.22006] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22007` | Temperatureingang für Messwert (Ausgang 10) [5.22007] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22008` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.22008] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22009` | Temperatureingang für Grenzwert (Ausgang 10) [5.22009] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22010` | Messwert < Grenzwert (Ausgang 10) [5.22010] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22011` | Messwert ≥ Grenzwert (Ausgang 10) [5.22011] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22012` | Verknüpfte Schaltfunktion (Ausgang 10) [5.22012] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22013` | Verknüpfte Funktion EIN => (Ausgang 10) [5.22013] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22014` | Verknüpfte Funktion AUS => (Ausgang 10) [5.22014] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22015` | Programm-Typ (Ausgang 10) [5.22015] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22016` | Verwendeter Schalt-Eingang (Ausgang 10) [5.22016] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22017` | Externer Schalter ein (Ausgang 10) [5.22017] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22018` | Externer Schalter aus (Ausgang 10) [5.22018] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22019` | Funktion des externen Tasters (Ausgang 10) [5.22019] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22020` | Anderer Ausgang (Ausgang 10) [5.22020] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22021` | Anderer Ausgang EIN => (Ausgang 10) [5.22021] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22022` | Anderer Ausgang AUS => (Ausgang 10) [5.22022] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22023` | Temperatureingang für Messwert (Ausgang 10) [5.22023] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22024` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 10) [5.22024] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22025` | Temperatureingang für Grenzwert (Ausgang 10) [5.22025] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22026` | Messwert < Grenzwert (Ausgang 10) [5.22026] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22027` | Messwert ≥ Grenzwert (Ausgang 10) [5.22027] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22028` | Verknüpfte Schaltfunktion (Ausgang 10) [5.22028] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22029` | Verknüpfte Funktion EIN => (Ausgang 10) [5.22029] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22030` | Verknüpfte Funktion AUS => (Ausgang 10) [5.22030] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22031` | Schaltet "Universal 10" Rinne/Bodenablauf? | 7494=Nein: Andere Funktion, 7496=Ja: EIN = Rinne (Skimmer), 7520=Ja: EIN = Bodenablauf |
| `5.22032` | Öffne Bodenablauf im Trockenlaufschutz | 7003=Ja, 7004=Nein |
| `5.22033` | Erste Rückspülung ist erfolgt | 7003=Ja, 7004=Nein |
| `5.22034` | Letzte Rückspülung war ungeplant | 7003=Ja, 7004=Nein |
| `5.22035` | Zum Testen: Timeout 1 min statt 6 h | 7003=Ja, 7004=Nein |
| `5.22036` | Dosierung blockieren durch Ausgang (Ausgang 3) | 7003=Ja, 7004=Nein |
| `5.22037` | Dosierung blockieren wenn Ausgang... (Ausgang 3) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22038` | Dosierung blockieren durch Ausgang (Ausgang 4) | 7003=Ja, 7004=Nein |
| `5.22039` | Dosierung blockieren wenn Ausgang... (Ausgang 4) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22040` | Dosierung blockieren durch Ausgang (Ausgang 5) | 7003=Ja, 7004=Nein |
| `5.22041` | Dosierung blockieren wenn Ausgang... (Ausgang 5) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22042` | Dosierung blockieren durch Ausgang (Ausgang 7) | 7003=Ja, 7004=Nein |
| `5.22043` | Dosierung blockieren wenn Ausgang... (Ausgang 7) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22044` | Dosierung blockieren durch Ausgang (Ausgang 8) | 7003=Ja, 7004=Nein |
| `5.22045` | Dosierung blockieren wenn Ausgang... (Ausgang 8) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22046` | Dosierung blockieren durch Ausgang (Ausgang 9) | 7003=Ja, 7004=Nein |
| `5.22047` | Dosierung blockieren wenn Ausgang... (Ausgang 9) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22048` | Dosierung blockieren durch Ausgang (Ausgang 10) | 7003=Ja, 7004=Nein |
| `5.22049` | Dosierung blockieren wenn Ausgang... (Ausgang 10) | 7290=Ausgang EIN, 7291=Ausgang AUS |
| `5.22050` | Verknüpfte Schaltfunktion (Ausgang 3) [5.22050] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22051` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 3) [5.22051] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22052` | Temperatureingang für Messwert (Ausgang 3) [5.22052] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22053` | Temperatureingang für Grenzwert (Ausgang 3) [5.22053] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22054` | Messwert < Grenzwert (Ausgang 3) [5.22054] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22055` | Messwert ≥ Grenzwert (Ausgang 3) [5.22055] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22056` | Programm-Typ (Ausgang 3) [5.22056] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22057` | Verwendeter Schalt-Eingang (Ausgang 3) [5.22057] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22058` | Anderer Ausgang (Ausgang 3) [5.22058] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22059` | Verknüpfte Schaltfunktion (Ausgang 3) [5.22059] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22060` | Externer Schalter ein (Ausgang 3) [5.22060] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22061` | Externer Schalter aus (Ausgang 3) [5.22061] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22062` | Funktion des externen Tasters (Ausgang 3) [5.22062] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22063` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 3) [5.22063] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22064` | Temperatureingang für Messwert (Ausgang 3) [5.22064] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22065` | Temperatureingang für Grenzwert (Ausgang 3) [5.22065] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22066` | Messwert < Grenzwert (Ausgang 3) [5.22066] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22067` | Messwert ≥ Grenzwert (Ausgang 3) [5.22067] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22068` | Programm-Typ (Ausgang 3) [5.22068] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22069` | Verwendeter Schalt-Eingang (Ausgang 3) [5.22069] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22070` | Anderer Ausgang (Ausgang 3) [5.22070] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22071` | Verknüpfte Schaltfunktion (Ausgang 3) [5.22071] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22072` | Externer Schalter ein (Ausgang 3) [5.22072] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22073` | Externer Schalter aus (Ausgang 3) [5.22073] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22074` | Funktion des externen Tasters (Ausgang 3) [5.22074] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22075` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 3) [5.22075] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22076` | Temperatureingang für Messwert (Ausgang 3) [5.22076] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22077` | Temperatureingang für Grenzwert (Ausgang 3) [5.22077] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22078` | Messwert < Grenzwert (Ausgang 3) [5.22078] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22079` | Messwert ≥ Grenzwert (Ausgang 3) [5.22079] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22080` | Verknüpfte Schaltfunktion (Ausgang 4) [5.22080] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22081` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 4) [5.22081] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22082` | Temperatureingang für Messwert (Ausgang 4) [5.22082] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22083` | Temperatureingang für Grenzwert (Ausgang 4) [5.22083] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22084` | Messwert < Grenzwert (Ausgang 4) [5.22084] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22085` | Messwert ≥ Grenzwert (Ausgang 4) [5.22085] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22086` | Programm-Typ (Ausgang 4) [5.22086] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22087` | Verwendeter Schalt-Eingang (Ausgang 4) [5.22087] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22088` | Anderer Ausgang (Ausgang 4) [5.22088] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22089` | Verknüpfte Schaltfunktion (Ausgang 4) [5.22089] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22090` | Externer Schalter ein (Ausgang 4) [5.22090] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22091` | Externer Schalter aus (Ausgang 4) [5.22091] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22092` | Funktion des externen Tasters (Ausgang 4) [5.22092] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22093` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 4) [5.22093] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22094` | Temperatureingang für Messwert (Ausgang 4) [5.22094] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22095` | Temperatureingang für Grenzwert (Ausgang 4) [5.22095] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22096` | Messwert < Grenzwert (Ausgang 4) [5.22096] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22097` | Messwert ≥ Grenzwert (Ausgang 4) [5.22097] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22098` | Programm-Typ (Ausgang 4) [5.22098] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22099` | Verwendeter Schalt-Eingang (Ausgang 4) [5.22099] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22100` | Anderer Ausgang (Ausgang 4) [5.22100] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22101` | Verknüpfte Schaltfunktion (Ausgang 4) [5.22101] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22102` | Externer Schalter ein (Ausgang 4) [5.22102] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22103` | Externer Schalter aus (Ausgang 4) [5.22103] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22104` | Funktion des externen Tasters (Ausgang 4) [5.22104] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22105` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 4) [5.22105] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22106` | Temperatureingang für Messwert (Ausgang 4) [5.22106] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22107` | Temperatureingang für Grenzwert (Ausgang 4) [5.22107] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22108` | Messwert < Grenzwert (Ausgang 4) [5.22108] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22109` | Messwert ≥ Grenzwert (Ausgang 4) [5.22109] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22110` | Verknüpfte Schaltfunktion (Ausgang 5) [5.22110] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22111` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 5) [5.22111] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22112` | Temperatureingang für Messwert (Ausgang 5) [5.22112] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22113` | Temperatureingang für Grenzwert (Ausgang 5) [5.22113] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22114` | Messwert < Grenzwert (Ausgang 5) [5.22114] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22115` | Messwert ≥ Grenzwert (Ausgang 5) [5.22115] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22116` | Programm-Typ (Ausgang 5) [5.22116] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22117` | Verwendeter Schalt-Eingang (Ausgang 5) [5.22117] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22118` | Anderer Ausgang (Ausgang 5) [5.22118] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22119` | Verknüpfte Schaltfunktion (Ausgang 5) [5.22119] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22120` | Externer Schalter ein (Ausgang 5) [5.22120] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22121` | Externer Schalter aus (Ausgang 5) [5.22121] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22122` | Funktion des externen Tasters (Ausgang 5) [5.22122] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22123` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 5) [5.22123] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22124` | Temperatureingang für Messwert (Ausgang 5) [5.22124] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22125` | Temperatureingang für Grenzwert (Ausgang 5) [5.22125] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22126` | Messwert < Grenzwert (Ausgang 5) [5.22126] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22127` | Messwert ≥ Grenzwert (Ausgang 5) [5.22127] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22128` | Programm-Typ (Ausgang 5) [5.22128] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22129` | Verwendeter Schalt-Eingang (Ausgang 5) [5.22129] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22130` | Anderer Ausgang (Ausgang 5) [5.22130] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22131` | Verknüpfte Schaltfunktion (Ausgang 5) [5.22131] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22132` | Externer Schalter ein (Ausgang 5) [5.22132] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22133` | Externer Schalter aus (Ausgang 5) [5.22133] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22134` | Funktion des externen Tasters (Ausgang 5) [5.22134] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22135` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 5) [5.22135] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22136` | Temperatureingang für Messwert (Ausgang 5) [5.22136] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22137` | Temperatureingang für Grenzwert (Ausgang 5) [5.22137] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22138` | Messwert < Grenzwert (Ausgang 5) [5.22138] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22139` | Messwert ≥ Grenzwert (Ausgang 5) [5.22139] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22140` | Verknüpfte Schaltfunktion (Ausgang 6) [5.22140] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22141` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 6) [5.22141] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22142` | Temperatureingang für Messwert (Ausgang 6) [5.22142] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22143` | Temperatureingang für Grenzwert (Ausgang 6) [5.22143] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22144` | Messwert < Grenzwert (Ausgang 6) [5.22144] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22145` | Messwert ≥ Grenzwert (Ausgang 6) [5.22145] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22146` | Programm-Typ (Ausgang 6) [5.22146] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22147` | Verwendeter Schalt-Eingang (Ausgang 6) [5.22147] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22148` | Anderer Ausgang (Ausgang 6) [5.22148] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22149` | Verknüpfte Schaltfunktion (Ausgang 6) [5.22149] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22150` | Externer Schalter ein (Ausgang 6) [5.22150] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22151` | Externer Schalter aus (Ausgang 6) [5.22151] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22152` | Funktion des externen Tasters (Ausgang 6) [5.22152] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22153` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 6) [5.22153] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22154` | Temperatureingang für Messwert (Ausgang 6) [5.22154] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22155` | Temperatureingang für Grenzwert (Ausgang 6) [5.22155] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22156` | Messwert < Grenzwert (Ausgang 6) [5.22156] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22157` | Messwert ≥ Grenzwert (Ausgang 6) [5.22157] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22158` | Programm-Typ (Ausgang 6) [5.22158] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22159` | Verwendeter Schalt-Eingang (Ausgang 6) [5.22159] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22160` | Anderer Ausgang (Ausgang 6) [5.22160] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22161` | Verknüpfte Schaltfunktion (Ausgang 6) [5.22161] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22162` | Externer Schalter ein (Ausgang 6) [5.22162] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22163` | Externer Schalter aus (Ausgang 6) [5.22163] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22164` | Funktion des externen Tasters (Ausgang 6) [5.22164] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22165` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 6) [5.22165] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22166` | Temperatureingang für Messwert (Ausgang 6) [5.22166] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22167` | Temperatureingang für Grenzwert (Ausgang 6) [5.22167] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22168` | Messwert < Grenzwert (Ausgang 6) [5.22168] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22169` | Messwert ≥ Grenzwert (Ausgang 6) [5.22169] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22170` | Verknüpfte Schaltfunktion (Ausgang 7) [5.22170] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22171` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 7) [5.22171] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22172` | Temperatureingang für Messwert (Ausgang 7) [5.22172] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22173` | Temperatureingang für Grenzwert (Ausgang 7) [5.22173] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22174` | Messwert < Grenzwert (Ausgang 7) [5.22174] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22175` | Messwert ≥ Grenzwert (Ausgang 7) [5.22175] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22176` | Programm-Typ (Ausgang 7) [5.22176] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22177` | Verwendeter Schalt-Eingang (Ausgang 7) [5.22177] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22178` | Anderer Ausgang (Ausgang 7) [5.22178] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22179` | Verknüpfte Schaltfunktion (Ausgang 7) [5.22179] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22180` | Externer Schalter ein (Ausgang 7) [5.22180] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22181` | Externer Schalter aus (Ausgang 7) [5.22181] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22182` | Funktion des externen Tasters (Ausgang 7) [5.22182] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22183` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 7) [5.22183] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22184` | Temperatureingang für Messwert (Ausgang 7) [5.22184] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22185` | Temperatureingang für Grenzwert (Ausgang 7) [5.22185] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22186` | Messwert < Grenzwert (Ausgang 7) [5.22186] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22187` | Messwert ≥ Grenzwert (Ausgang 7) [5.22187] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22188` | Programm-Typ (Ausgang 7) [5.22188] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22189` | Verwendeter Schalt-Eingang (Ausgang 7) [5.22189] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22190` | Anderer Ausgang (Ausgang 7) [5.22190] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22191` | Verknüpfte Schaltfunktion (Ausgang 7) [5.22191] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22192` | Externer Schalter ein (Ausgang 7) [5.22192] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22193` | Externer Schalter aus (Ausgang 7) [5.22193] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22194` | Funktion des externen Tasters (Ausgang 7) [5.22194] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22195` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 7) [5.22195] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22196` | Temperatureingang für Messwert (Ausgang 7) [5.22196] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22197` | Temperatureingang für Grenzwert (Ausgang 7) [5.22197] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22198` | Messwert < Grenzwert (Ausgang 7) [5.22198] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22199` | Messwert ≥ Grenzwert (Ausgang 7) [5.22199] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22200` | Verknüpfte Schaltfunktion (Ausgang 8) [5.22200] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22201` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 8) [5.22201] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22202` | Temperatureingang für Messwert (Ausgang 8) [5.22202] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22203` | Temperatureingang für Grenzwert (Ausgang 8) [5.22203] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22204` | Messwert < Grenzwert (Ausgang 8) [5.22204] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22205` | Messwert ≥ Grenzwert (Ausgang 8) [5.22205] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22206` | Programm-Typ (Ausgang 8) [5.22206] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22207` | Verwendeter Schalt-Eingang (Ausgang 8) [5.22207] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22208` | Anderer Ausgang (Ausgang 8) [5.22208] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22209` | Verknüpfte Schaltfunktion (Ausgang 8) [5.22209] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22210` | Externer Schalter ein (Ausgang 8) [5.22210] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22211` | Externer Schalter aus (Ausgang 8) [5.22211] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22212` | Funktion des externen Tasters (Ausgang 8) [5.22212] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22213` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 8) [5.22213] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22214` | Temperatureingang für Messwert (Ausgang 8) [5.22214] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22215` | Temperatureingang für Grenzwert (Ausgang 8) [5.22215] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22216` | Messwert < Grenzwert (Ausgang 8) [5.22216] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22217` | Messwert ≥ Grenzwert (Ausgang 8) [5.22217] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22218` | Programm-Typ (Ausgang 8) [5.22218] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22219` | Verwendeter Schalt-Eingang (Ausgang 8) [5.22219] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22220` | Anderer Ausgang (Ausgang 8) [5.22220] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22221` | Verknüpfte Schaltfunktion (Ausgang 8) [5.22221] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22222` | Externer Schalter ein (Ausgang 8) [5.22222] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22223` | Externer Schalter aus (Ausgang 8) [5.22223] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22224` | Funktion des externen Tasters (Ausgang 8) [5.22224] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22225` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 8) [5.22225] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22226` | Temperatureingang für Messwert (Ausgang 8) [5.22226] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22227` | Temperatureingang für Grenzwert (Ausgang 8) [5.22227] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22228` | Messwert < Grenzwert (Ausgang 8) [5.22228] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22229` | Messwert ≥ Grenzwert (Ausgang 8) [5.22229] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22230` | Verknüpfte Schaltfunktion (Ausgang 9) [5.22230] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22231` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 9) [5.22231] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22232` | Temperatureingang für Messwert (Ausgang 9) [5.22232] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22233` | Temperatureingang für Grenzwert (Ausgang 9) [5.22233] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22234` | Messwert < Grenzwert (Ausgang 9) [5.22234] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22235` | Messwert ≥ Grenzwert (Ausgang 9) [5.22235] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22236` | Programm-Typ (Ausgang 9) [5.22236] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22237` | Verwendeter Schalt-Eingang (Ausgang 9) [5.22237] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22238` | Anderer Ausgang (Ausgang 9) [5.22238] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22239` | Verknüpfte Schaltfunktion (Ausgang 9) [5.22239] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22240` | Externer Schalter ein (Ausgang 9) [5.22240] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22241` | Externer Schalter aus (Ausgang 9) [5.22241] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22242` | Funktion des externen Tasters (Ausgang 9) [5.22242] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22243` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 9) [5.22243] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22244` | Temperatureingang für Messwert (Ausgang 9) [5.22244] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22245` | Temperatureingang für Grenzwert (Ausgang 9) [5.22245] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22246` | Messwert < Grenzwert (Ausgang 9) [5.22246] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22247` | Messwert ≥ Grenzwert (Ausgang 9) [5.22247] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22248` | Programm-Typ (Ausgang 9) [5.22248] | 7006=Inaktiv, 7217=Ein-/Ausschalter (IN), 7218=Taster (IN), 7471=Anderer Relais-Ausgang, 7479=Gebundenes Cl (UV-System), 7480=Freies Chlor (Zusatzpumpe), 7513=Andere Schaltfunktion, 7481=Temperatur-Grenzwert, 7483=Überlaufschutz, 7482=Trockenlaufschutz, 7519=Rückspülung |
| `5.22249` | Verwendeter Schalt-Eingang (Ausgang 9) [5.22249] | 7231=Keiner, 7227=IN 1 [6], 7228=IN 2 [7], 7229=IN 3 [8], 7230=IN 4 [9] |
| `5.22250` | Anderer Ausgang (Ausgang 9) [5.22250] | 7292=Keiner, 7219=OUT 1 [26], 7220=OUT 2 [27], 7221=OUT 3 [30], 7222=OUT 4 [31], 7366=Desinf. [20], 7226=pH- [21], 7225=pH+ [22], 7367=Alarm [25], 7376=OUT A1[R4+], 7377=OUT A2[R4+], 7378=OUT A3[R4+], 7379=OUT A4[R4+], 7459=OUT B1[R4+], 7460=OUT B2[R4+], 7461=OUT B3[R4+], 7462=OUT B4[R4+], 7463=OUT C1[R4+], 7464=OUT C2[R4+], 7465=OUT C3[R4+], 7466=OUT C4[R4+] |
| `5.22251` | Verknüpfte Schaltfunktion (Ausgang 9) [5.22251] | 7006=Inaktiv, 7503=Universal 1, 7504=Universal 2, 7505=Universal 3, 7506=Universal 4, 7507=Universal 5, 7508=Universal 6, 7509=Universal 7, 7510=Universal 8, 7511=Universal 9, 7512=Universal 10 |
| `5.22252` | Externer Schalter ein (Ausgang 9) [5.22252] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22253` | Externer Schalter aus (Ausgang 9) [5.22253] | 7233=Ausgang AUS, 7234=Ausgang AUTO, 7232=Ausgang EIN |
| `5.22254` | Funktion des externen Tasters (Ausgang 9) [5.22254] | 7235=Timer starten, 7236=Ausgang ein/aus |
| `5.22255` | Art des Grenzwerts (fest oder Messeingang) (Ausgang 9) [5.22255] | 7499=Fester Grenzwert, 7500=Messwert als Grenzwert |
| `5.22256` | Temperatureingang für Messwert (Ausgang 9) [5.22256] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22257` | Temperatureingang für Grenzwert (Ausgang 9) [5.22257] | 7006=Inaktiv, 7260=T1 (Eingang Temp.1 [3]), 7261=T2 (Eingang Temp.2 [4]), 7262=T3 (Eingang Temp.3 [5]) |
| `5.22258` | Messwert < Grenzwert (Ausgang 9) [5.22258] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22259` | Messwert ≥ Grenzwert (Ausgang 9) [5.22259] | 7232=Ausgang EIN, 7234=Ausgang AUTO, 7233=Ausgang AUS |
| `5.22260` | Zeitschaltuhr aktiv (Ausgang 1, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22261` | Zeitschaltuhr aktiv (Ausgang 1, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22262` | Zeitschaltuhr aktiv (Ausgang 1, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22263` | Zeitschaltuhr aktiv (Ausgang 1, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22264` | Zeitschaltuhr aktiv (Ausgang 1, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22265` | Zeitschaltuhr aktiv (Ausgang 1, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22266` | Zeitschaltuhr aktiv (Ausgang 2, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22267` | Zeitschaltuhr aktiv (Ausgang 2, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22268` | Zeitschaltuhr aktiv (Ausgang 2, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22269` | Zeitschaltuhr aktiv (Ausgang 2, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22270` | Zeitschaltuhr aktiv (Ausgang 2, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22271` | Zeitschaltuhr aktiv (Ausgang 2, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22272` | Zeitschaltuhr aktiv (Ausgang 3, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22273` | Zeitschaltuhr aktiv (Ausgang 3, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22274` | Zeitschaltuhr aktiv (Ausgang 3, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22275` | Zeitschaltuhr aktiv (Ausgang 3, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22276` | Zeitschaltuhr aktiv (Ausgang 3, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22277` | Zeitschaltuhr aktiv (Ausgang 3, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22278` | Zeitschaltuhr aktiv (Ausgang 4, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22279` | Zeitschaltuhr aktiv (Ausgang 4, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22280` | Zeitschaltuhr aktiv (Ausgang 4, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22281` | Zeitschaltuhr aktiv (Ausgang 4, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22282` | Zeitschaltuhr aktiv (Ausgang 4, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22283` | Zeitschaltuhr aktiv (Ausgang 4, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22284` | Zeitschaltuhr aktiv (Ausgang 5, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22285` | Zeitschaltuhr aktiv (Ausgang 5, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22286` | Zeitschaltuhr aktiv (Ausgang 5, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22287` | Zeitschaltuhr aktiv (Ausgang 5, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22288` | Zeitschaltuhr aktiv (Ausgang 5, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22289` | Zeitschaltuhr aktiv (Ausgang 5, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22290` | Zeitschaltuhr aktiv (Ausgang 6, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22291` | Zeitschaltuhr aktiv (Ausgang 6, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22292` | Zeitschaltuhr aktiv (Ausgang 6, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22293` | Zeitschaltuhr aktiv (Ausgang 6, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22294` | Zeitschaltuhr aktiv (Ausgang 6, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22295` | Zeitschaltuhr aktiv (Ausgang 6, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22296` | Zeitschaltuhr aktiv (Ausgang 7, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22297` | Zeitschaltuhr aktiv (Ausgang 7, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22298` | Zeitschaltuhr aktiv (Ausgang 7, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22299` | Zeitschaltuhr aktiv (Ausgang 7, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22300` | Zeitschaltuhr aktiv (Ausgang 7, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22301` | Zeitschaltuhr aktiv (Ausgang 7, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22302` | Zeitschaltuhr aktiv (Ausgang 8, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22303` | Zeitschaltuhr aktiv (Ausgang 8, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22304` | Zeitschaltuhr aktiv (Ausgang 8, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22305` | Zeitschaltuhr aktiv (Ausgang 8, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22306` | Zeitschaltuhr aktiv (Ausgang 8, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22307` | Zeitschaltuhr aktiv (Ausgang 8, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22308` | Zeitschaltuhr aktiv (Ausgang 9, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22309` | Zeitschaltuhr aktiv (Ausgang 9, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22310` | Zeitschaltuhr aktiv (Ausgang 9, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22311` | Zeitschaltuhr aktiv (Ausgang 9, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22312` | Zeitschaltuhr aktiv (Ausgang 9, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22313` | Zeitschaltuhr aktiv (Ausgang 9, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22314` | Zeitschaltuhr aktiv (Ausgang 10, T1) | 7005=Aktiv, 7006=Inaktiv |
| `5.22315` | Zeitschaltuhr aktiv (Ausgang 10, T2) | 7005=Aktiv, 7006=Inaktiv |
| `5.22316` | Zeitschaltuhr aktiv (Ausgang 10, T3) | 7005=Aktiv, 7006=Inaktiv |
| `5.22317` | Zeitschaltuhr aktiv (Ausgang 10, T4) | 7005=Aktiv, 7006=Inaktiv |
| `5.22318` | Zeitschaltuhr aktiv (Ausgang 10, T5) | 7005=Aktiv, 7006=Inaktiv |
| `5.22319` | Zeitschaltuhr aktiv (Ausgang 10, T6) | 7005=Aktiv, 7006=Inaktiv |
| `5.22320` | Zeitschaltuhr aktiv (pump t1 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.22321` | Zeitschaltuhr aktiv (pump t2 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.22322` | Zeitschaltuhr aktiv (pump t3 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.22323` | Zeitschaltuhr aktiv (pump t4 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.22324` | Zeitschaltuhr aktiv (pump t5 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.22325` | Zeitschaltuhr aktiv (pump t6 active) | 7005=Aktiv, 7006=Inaktiv |
| `5.22326` | MQTT Datenkommunikation für App verwenden | 7005=Aktiv, 7006=Inaktiv |
| `5.22327` | Betriebsart Schwallwasserbehälter | 7427=Automatik-Betrieb, 7407=Aus |
| `5.22328` | Schwallwasserbehältersteuerung (btc mode menu) | 7003=Ja, 7004=Nein |
| `5.22329` | Schwallwasserbehältersteuerung (btc buttons in context menu) | 7003=Ja, 7004=Nein |
| `5.22330` | Rückspülung (backwash mode menu) | 7003=Ja, 7004=Nein |
| `5.22331` | Rückspülung (backwash buttons in context menu) | 7003=Ja, 7004=Nein |
| `5.22332` | Rückspülung BTC-Auslöser scharf | 7003=Ja, 7004=Nein |
| `5.6001` | Geräte-Typ (Konfig-Modul) | 7368=PoolManager Cl/Br/O2, 7369=PoolManager Cl/Br/O2 (AS), 7370=PoolManager PRO, 7472=PoolManager PRO (REPS), 7125=ANALYT 2, 7127=ANALYT 3, 7371=ANALYT 3 Hotel |
| `5.6002` | Aktuelle Pflegemethode (type current var) | 7131=PoolManager Cl, 7132=PoolManager Br, 7130=PoolManager O2 |
| `5.6003` | Flow-Eingang IN 1 [6] / BNC | 7001=Ein, 7002=Aus |
| `5.6004` | Betriebszustand pH | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6005` | Betriebszustand Chlor | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6006` | Betriebszustand Redox (mV) | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6007` | Betriebszustand O2 (BayroSoft) | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6008` | Dosierrichtung pH (ph current dos dir) | 7118=D+, 7119=D-, 7121=D+, 7122=M |
| `5.6009` | Dosierrichtung Chlor (cl current dos dir) | 7118=D+, 7119=D-, 7121=D+, 7122=M |
| `5.6010` | Dosierrichtung Redox (mV) | 7118=D+, 7119=D-, 7121=D+, 7122=M |
| `5.6011` | Dosierrichtung O2 (BayroSoft) | 7118=D+, 7119=D-, 7121=D+, 7122=M |
| `5.6012` | Pumpe pH | 7001=Ein, 7002=Aus |
| `5.6013` | Pumpe Chlor | 7001=Ein, 7002=Aus |
| `5.6014` | Dosierung Brom | 7001=Ein, 7002=Aus |
| `5.6015` | Pumpe Redox (mV) | 7001=Ein, 7002=Aus |
| `5.6016` | Pumpe O2 (BayroSoft) | 7001=Ein, 7002=Aus |
| `5.6017` | Niveau Desinfektion [BNC] | 7001=Ein, 7002=Aus |
| `5.6018` | Niveau pH [BNC] | 7001=Ein, 7002=Aus |
| `5.6019` | Flow-Eingang (OMRON) | 7001=Ein, 7002=Aus |
| `5.6020` | Eingang IN 1 [6] | 7001=Ein, 7002=Aus |
| `5.6021` | Eingang IN 2 [7] | 7001=Ein, 7002=Aus |
| `5.6022` | Eingang IN 3 [8] | 7001=Ein, 7002=Aus |
| `5.6023` | Eingang IN 4 [9] | 7001=Ein, 7002=Aus |
| `5.6024` | Wochentag | 7022=Montag, 7023=Dienstag, 7024=Mittwoch, 7025=Donnerstag, 7026=Freitag, 7027=Samstag, 7028=Sonntag |
| `5.6025` | Heizung (t op status) | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6026` | Heizung (t dos status) | 7005=Aktiv, 7006=Inaktiv |
| `5.6027` | Heizen | 7001=Ein, 7002=Aus |
| `5.6028` | Out 1 (Ausgang 1) [5.6028] | 7001=Ein, 7002=Aus |
| `5.6029` | Out 2 (Ausgang 2) [5.6029] | 7001=Ein, 7002=Aus |
| `5.6030` | Out 3 (Ausgang 3) [5.6030] | 7001=Ein, 7002=Aus |
| `5.6031` | Out 4 (Ausgang 4) [5.6031] | 7001=Ein, 7002=Aus |
| `5.6032` | pH (ph on off) | 7001=Ein, 7002=Aus |
| `5.6033` | Cl (cl on off) | 7001=Ein, 7002=Aus |
| `5.6034` | Br (br on off) | 7001=Ein, 7002=Aus |
| `5.6035` | mV (mv on off) | 7001=Ein, 7002=Aus |
| `5.6036` | O2 (o2 on off) | 7001=Ein, 7002=Aus |
| `5.6037` | Filterpumpe (pump on off) | 7001=Ein, 7002=Aus |
| `5.6038` | Flockmatic (flock on off) | 7001=Ein, 7002=Aus |
| `5.6039` | Heizung (t on) | 7001=Ein, 7002=Aus |
| `5.6040` | Solar (solar on) | 7001=Ein, 7002=Aus |
| `5.6041` | Salz-Elektrolyse (salt on off) | 7001=Ein, 7002=Aus |
| `5.6042` | Eco-Betrieb (eco on off) | 7001=Ein, 7002=Aus |
| `5.6043` | Master on/off (master on off) | 7001=Ein, 7002=Aus |
| `5.6044` | Konfig-Modul | 7368=PoolManager Cl/Br/O2, 7369=PoolManager Cl/Br/O2 (AS), 7370=PoolManager PRO, 7472=PoolManager PRO (REPS), 7125=ANALYT 2, 7127=ANALYT 3, 7371=ANALYT 3 Hotel, 7372=Universal (Menü), 7373=Produktions-Test, 7123=Kein Konfig-Modul |
| `5.6045` | Solar (solar op status) | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6046` | Solar (solar dos status) | 7005=Aktiv, 7006=Inaktiv |
| `5.6047` | Solar (solar on off) | 7001=Ein, 7002=Aus |
| `5.6048` | Betriebszustand Brom | 7007=Auto, 7008=Hand, 7002=Aus, 7012=Alarm, 7013=Verzögerung, 7014=Flow, 7015=Einschaltverz., 7016=Niveau, 7017=Dosierung, 7018=Hand, 7019=Uhrzeit, 7302=Blockiert, 7001=Ein |
| `5.6049` | Dosierrichtung Brom (br current dos dir) | 7118=D+, 7119=D-, 7121=D+, 7122=M |
| `5.6050` | Portalstatus pH | 7436=ok, 7437=warning, 7438=alarm |
| `5.6051` | Portalstatus Chlor | 7436=ok, 7437=warning, 7438=alarm |
| `5.6052` | Portalstatus Brom | 7436=ok, 7437=warning, 7438=alarm |
| `5.6053` | Portalstatus Redox | 7436=ok, 7437=warning, 7438=alarm |
| `5.6054` | Portalstatus Temperatur 1 | 7436=ok, 7437=warning, 7438=alarm |
| `5.6055` | Portalstatus Sauerstoff | 7436=ok, 7437=warning, 7438=alarm |
| `5.6056` | Portalstatus gesamt | 7436=ok, 7437=warning, 7438=alarm |
| `5.6057` | Verbindungs-Status | 7439=✔ Webportal verbunden, 7440=! Keine Verbindung, 7441=! Verbindungsfehler, 7442=Verbindungsaufbau..., 7443=Verifiziere Verbindung..., 7444=Lade Konfiguration..., 7445=✔ Konfig. Erfolgreich, 7446=! Falsche Webportal PIN, 7447=✔ Konfiguration OK, 7448=! Unbekannte Serien-Nr., 7449=! Keine Serververbindung, 7450=! Interner Server Fehler, 7451=! Keine Web-Verbindung, 7452=! Ungültige Konfiguration, 7453=! Fehlende Konfiguration, 7454=! Status unbekannt, 7455=! Deaktiviert im Menü |
| `5.6058` | Out 5 | 7001=Ein, 7002=Aus |
| `5.6059` | Out 6 | 7001=Ein, 7002=Aus |
| `5.6060` | Out 7 | 7001=Ein, 7002=Aus |
| `5.6061` | Out 8 | 7001=Ein, 7002=Aus |
| `5.6062` | Out 9 | 7001=Ein, 7002=Aus |
| `5.6063` | Out 10 | 7001=Ein, 7002=Aus |
| `5.6064` | Fill level in the pH canister | 7521=7521, 7522=7522, 7523=7523 |
| `5.6065` | Status of the pH module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6066` | Fill level in the chlorine (Cl) canister | 7521=7521, 7522=7522, 7523=7523 |
| `5.6067` | Status of the chlorine (Cl) module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6068` | Fill level in the chlorine (Cl) canister (redox control) | 7521=7521, 7522=7522, 7523=7523 |
| `5.6069` | Status of the redox module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6070` | Fill level in the Bayrosoft (O2) canister | 7521=7521, 7522=7522, 7523=7523 |
| `5.6071` | Status of the Bayrosoft (O2) module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6072` | Status of the bromine (Br) module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6073` | Status of function OUT1 (Universal 1) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6074` | Status of function OUT2 (Universal 2) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6075` | Status of function OUT3 (Universal 3) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6076` | Status of function OUT4 (Universal 4) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6077` | Status of function OUT5 (Universal 5) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6078` | Status of function OUT6 (Universal 6) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6079` | Status of function OUT7 (Universal 7) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6080` | Status of function OUT8 (Universal 8) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6081` | Status of function OUT9 (Universal 9) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6082` | Status of function OUT10 (Universal 10) | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6083` | Current speed of the filter pump (or OFF) | 7239=Filterpumpe aus, 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.6084` | Available speeds for the filter pump | 7241=Eco-Betrieb, 7240=Normal-Betrieb, 7242=Erhöhte Leistung |
| `5.6085` | Status of the Balance Tank Control module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6086` | Current mode of the Balance Tank Control | 7528=7528, 7529=7529, 7530=7530, 7531=7531, 7532=7532, 7533=7533 |
| `5.6087` | Status of the Whirlpool module | 7524=7524, 7525=7525, 7526=7526, 7527=7527 |
| `5.6088` | Whirlpool function ON / OFF | 7001=Ein, 7002=Aus |
| `5.6089` | Whirlpool heating ON / OFF | 7001=Ein, 7002=Aus |
| `5.6090` | pH vorhanden | 7003=Ja, 7004=Nein |
| `5.6091` | Chlor vorhanden | 7003=Ja, 7004=Nein |
| `5.6092` | Brom vorhanden | 7003=Ja, 7004=Nein |
| `5.6093` | Redoxmessung vorhanden | 7003=Ja, 7004=Nein |
| `5.6094` | Chlordosierung über Redox vorhanden | 7003=Ja, 7004=Nein |
| `5.6095` | Sauerstoff vorhanden | 7003=Ja, 7004=Nein |
| `5.6096` | Temperatur 1 vorhanden | 7003=Ja, 7004=Nein |
| `5.6097` | Temperatur 2 vorhanden | 7003=Ja, 7004=Nein |
| `5.6098` | Temperatur 3 vorhanden | 7003=Ja, 7004=Nein |
| `5.6099` | Heizung vorhanden | 7003=Ja, 7004=Nein |
| `5.6100` | Solar vorhanden | 7003=Ja, 7004=Nein |
| `5.6101` | Pumpe vorhanden | 7003=Ja, 7004=Nein |
| `5.6102` | BTC vorhanden | 7003=Ja, 7004=Nein |
| `5.6103` | Rückspülung vorhanden | 7003=Ja, 7004=Nein |
| `5.6104` | Ausgang 1 vorhanden | 7003=Ja, 7004=Nein |
| `5.6105` | Ausgang 2 vorhanden | 7003=Ja, 7004=Nein |
| `5.6106` | Ausgang 3 vorhanden | 7003=Ja, 7004=Nein |
| `5.6107` | Ausgang 4 vorhanden | 7003=Ja, 7004=Nein |
| `5.6108` | Ausgang 5 vorhanden | 7003=Ja, 7004=Nein |
| `5.6109` | Ausgang 6 vorhanden | 7003=Ja, 7004=Nein |
| `5.6110` | Ausgang 7 vorhanden | 7003=Ja, 7004=Nein |
| `5.6111` | Ausgang 8 vorhanden | 7003=Ja, 7004=Nein |
| `5.6112` | Ausgang 9 vorhanden | 7003=Ja, 7004=Nein |
| `5.6113` | Ausgang 10 vorhanden | 7003=Ja, 7004=Nein |
| `5.6114` | Whirlpool vorhanden | 7003=Ja, 7004=Nein |
| `5.6115` | Pv vorhanden | 7003=Ja, 7004=Nein |
| `5.6116` | Flockmittel vorhanden | 7003=Ja, 7004=Nein |
| `5.6117` | Mv dosing br vorhanden | 7003=Ja, 7004=Nein |
| `5.6118` | Verbindungs-Status MQTT (für App) | 7534=! Status unbekannt, 7535=✔ MQTT verbunden, 7536=! Keine Verbindung, 7537=! Verbindungsfehler, 7538=Verbindungsaufbau..., 7539=! Falsche Webportal PIN, 7540=! Deaktiviert im Menü, 7541=Warte auf Webportal, 7542=Registrierung OK, 7543=! Fehler Registrierung, 7544=! Gerät unbekannt, 7449=! Keine Serververbindung, 7451=! Keine Web-Verbindung |
