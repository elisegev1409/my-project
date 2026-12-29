// more cities with all their real streets. names, countries, people and time zones: GeoNames (CC BY 4.0), streets: OpenStreetMap (ODbL)
// name | country | latitude | longitude | thousand people | time zone | where the streets are
const XCC={"AO":"Angola","BF":"Burkina Faso","BJ":"Benin","CD":"Congo - Kinshasa","CF":"Central African Republic","CG":"Congo - Brazzaville","CI":"Côte d’Ivoire","CM":"Cameroon","DJ":"Djibouti","DZ":"Algeria","ET":"Ethiopia","GA":"Gabon","GN":"Guinea","KE":"Kenya","LY":"Libya","MA":"Morocco","ML":"Mali","MR":"Mauritania","MW":"Malawi","MZ":"Mozambique","NA":"Namibia","NE":"Niger","NG":"Nigeria","RW":"Rwanda","SD":"Sudan","SN":"Senegal","TD":"Chad","TG":"Togo","TZ":"Tanzania","UG":"Uganda","ZW":"Zimbabwe","AF":"Afghanistan","AM":"Armenia","AZ":"Azerbaijan","BD":"Bangladesh","CN":"China","GE":"Georgia","HK":"Hong Kong","ID":"Indonesia","IN":"India","JP":"Japan","KG":"Kyrgyzstan","KH":"Cambodia","KP":"North Korea","KR":"South Korea","KZ":"Kazakhstan","LA":"Laos","LK":"Sri Lanka","MM":"Myanmar","MN":"Mongolia","MY":"Malaysia","NP":"Nepal","PH":"Philippines","PK":"Pakistan","SG":"Singapore","TH":"Thailand","TJ":"Tajikistan","TM":"Turkmenistan","TW":"Taiwan","UZ":"Uzbekistan","VN":"Vietnam","AL":"Albania","AT":"Austria","BE":"Belgium","BG":"Bulgaria","BY":"Belarus","CH":"Switzerland","CZ":"Czechia","DE":"Germany","EE":"Estonia","ES":"Spain","FI":"Finland","FR":"France","GB":"United Kingdom","HR":"Croatia","HU":"Hungary","IE":"Ireland","IS":"Iceland","IT":"Italy","LT":"Lithuania","LV":"Latvia","MD":"Moldova","MK":"North Macedonia","NL":"Netherlands","NO":"Norway","PL":"Poland","PT":"Portugal","RO":"Romania","RS":"Serbia","RU":"Russia","SE":"Sweden","SI":"Slovenia","SK":"Slovakia","UA":"Ukraine","XK":"Kosovo","AE":"United Arab Emirates","CY":"Cyprus","EG":"Egypt","IL":"Israel","IQ":"Iraq","IR":"Iran","JO":"Jordan","LB":"Lebanon","OM":"Oman","QA":"Qatar","SA":"Saudi Arabia","SY":"Syria","TR":"Türkiye","YE":"Yemen","CA":"Canada","CR":"Costa Rica","CU":"Cuba","DO":"Dominican Republic","GT":"Guatemala","HN":"Honduras","HT":"Haiti","MX":"Mexico","NI":"Nicaragua","PA":"Panama","PR":"Puerto Rico","SV":"El Salvador","US":"United States","AU":"Australia","NZ":"New Zealand","AR":"Argentina","BO":"Bolivia","BR":"Brazil","CL":"Chile","CO":"Colombia","EC":"Ecuador","PE":"Peru","PY":"Paraguay","UY":"Uruguay","VE":"Venezuela"},XTZ=["Africa/Luanda","Africa/Ouagadougou","Africa/Porto-Novo","Africa/Kinshasa","Africa/Lubumbashi","Africa/Bangui","Africa/Brazzaville","Africa/Abidjan","Africa/Douala","Africa/Djibouti","Africa/Algiers","Africa/Addis_Ababa","Africa/Libreville","Africa/Conakry","Africa/Nairobi","Africa/Tripoli","Africa/Casablanca","Africa/Bamako","Africa/Nouakchott","Africa/Blantyre","Africa/Maputo","Africa/Windhoek","Africa/Niamey","Africa/Lagos","Africa/Kigali","Africa/Khartoum","Africa/Dakar","Africa/Ndjamena","Africa/Lome","Africa/Dar_es_Salaam","Africa/Kampala","Africa/Harare","Asia/Kabul","Asia/Yerevan","Asia/Baku","Asia/Dhaka","Asia/Shanghai","Asia/Tbilisi","Asia/Hong_Kong","Asia/Jakarta","Asia/Pontianak","Asia/Makassar","Asia/Kolkata","Asia/Tokyo","Asia/Bishkek","Asia/Phnom_Penh","Asia/Pyongyang","Asia/Seoul","Asia/Almaty","Asia/Vientiane","Asia/Colombo","Asia/Yangon","Asia/Ulaanbaatar","Asia/Kuala_Lumpur","Asia/Kathmandu","Asia/Manila","Asia/Karachi","Asia/Singapore","Asia/Bangkok","Asia/Dushanbe","Asia/Ashgabat","Asia/Taipei","Asia/Tashkent","Asia/Ho_Chi_Minh","Europe/Tirane","Europe/Vienna","Europe/Brussels","Europe/Sofia","Europe/Minsk","Europe/Zurich","Europe/Prague","Europe/Berlin","Europe/Tallinn","Atlantic/Canary","Europe/Madrid","Europe/Helsinki","Europe/Paris","Europe/London","Europe/Zagreb","Europe/Budapest","Europe/Dublin","Atlantic/Reykjavik","Europe/Rome","Europe/Vilnius","Europe/Riga","Europe/Chisinau","Europe/Skopje","Europe/Amsterdam","Europe/Oslo","Europe/Warsaw","Europe/Lisbon","Europe/Bucharest","Europe/Belgrade","Europe/Kaliningrad","Europe/Moscow","Europe/Volgograd","Europe/Astrakhan","Europe/Saratov","Europe/Samara","Europe/Ulyanovsk","Europe/Kirov","Asia/Yekaterinburg","Asia/Omsk","Asia/Barnaul","Asia/Novosibirsk","Asia/Novokuznetsk","Asia/Tomsk","Asia/Krasnoyarsk","Asia/Irkutsk","Asia/Chita","Asia/Vladivostok","Europe/Stockholm","Europe/Ljubljana","Europe/Bratislava","Europe/Kiev","Europe/Simferopol","Europe/Zaporozhye","Asia/Dubai","Asia/Nicosia","Asia/Famagusta","Africa/Cairo","Asia/Jerusalem","Asia/Baghdad","Asia/Tehran","Asia/Amman","Asia/Beirut","Asia/Muscat","Asia/Qatar","Asia/Riyadh","Asia/Damascus","Europe/Istanbul","Asia/Aden","America/Vancouver","America/Edmonton","America/Winnipeg","America/Toronto","America/Halifax","America/Costa_Rica","America/Havana","America/Nassau","America/Santo_Domingo","America/Guatemala","America/Tegucigalpa","America/Port-au-Prince","America/Tijuana","America/Mazatlan","America/Chihuahua","America/Hermosillo","America/Ojinaga","America/Mexico_City","America/Monterrey","America/Matamoros","America/Merida","America/Cancun","America/Managua","America/Panama","America/Puerto_Rico","America/El_Salvador","Pacific/Honolulu","America/Los_Angeles","America/Phoenix","America/Denver","America/Chicago","America/New_York","America/Detroit","Australia/Adelaide","Australia/Melbourne","Australia/Hobart","Pacific/Auckland","America/Argentina/Mendoza","America/Argentina/San_Juan","America/Argentina/Cordoba","America/Argentina/Tucuman","America/Argentina/Salta","America/Argentina/Buenos_Aires","America/La_Paz","America/Porto_Velho","America/Manaus","America/Sao_Paulo","America/Campo_Grande","America/Cuiaba","America/Belem","America/Fortaleza","America/Bahia","America/Maceio","America/Recife","America/Santiago","America/Bogota","America/Guayaquil","America/Lima","America/Asuncion","America/Montevideo","America/Caracas"],XRG={"AO":"Africa","BF":"Africa","BJ":"Africa","CD":"Africa","CF":"Africa","CG":"Africa","CI":"Africa","CM":"Africa","DJ":"Africa","DZ":"Africa","ET":"Africa","GA":"Africa","GN":"Africa","KE":"Africa","LY":"Africa","MA":"Africa","ML":"Africa","MR":"Africa","MW":"Africa","MZ":"Africa","NA":"Africa","NE":"Africa","NG":"Africa","RW":"Africa","SD":"Africa","SN":"Africa","TD":"Africa","TG":"Africa","TZ":"Africa","UG":"Africa","ZW":"Africa","AF":"Asia","AM":"Asia","AZ":"Asia","BD":"Asia","CN":"Asia","GE":"Asia","HK":"Asia","ID":"Asia","IN":"Asia","JP":"Asia","KG":"Asia","KH":"Asia","KP":"Asia","KR":"Asia","KZ":"Asia","LA":"Asia","LK":"Asia","MM":"Asia","MN":"Asia","MY":"Asia","NP":"Asia","PH":"Asia","PK":"Asia","SG":"Asia","TH":"Asia","TJ":"Asia","TM":"Asia","TW":"Asia","UZ":"Asia","VN":"Asia","AL":"Europe","AT":"Europe","BE":"Europe","BG":"Europe","BY":"Europe","CH":"Europe","CZ":"Europe","DE":"Europe","EE":"Europe","ES":"Europe","FI":"Europe","FR":"Europe","GB":"Europe","HR":"Europe","HU":"Europe","IE":"Europe","IS":"Europe","IT":"Europe","LT":"Europe","LV":"Europe","MD":"Europe","MK":"Europe","NL":"Europe","NO":"Europe","PL":"Europe","PT":"Europe","RO":"Europe","RS":"Europe","RU":"Europe","SE":"Europe","SI":"Europe","SK":"Europe","UA":"Europe","XK":"Europe","AE":"Middle East","CY":"Middle East","EG":"Middle East","IL":"Middle East","IQ":"Middle East","IR":"Middle East","JO":"Middle East","LB":"Middle East","OM":"Middle East","QA":"Middle East","SA":"Middle East","SY":"Middle East","TR":"Middle East","YE":"Middle East","CA":"North America","CR":"North America","CU":"North America","DO":"North America","GT":"North America","HN":"North America","HT":"North America","MX":"North America","NI":"North America","PA":"North America","PR":"North America","SV":"North America","US":"North America","AU":"Oceania","NZ":"Oceania","AR":"South America","BO":"South America","BR":"South America","CL":"South America","CO":"South America","EC":"South America","PE":"South America","PY":"South America","UY":"South America","VE":"South America"},XC=`Shanghai|CN|31.2222|121.4581|22315|36|2_43
Buenos Aires|AR|-34.6131|-58.3772|13076|174|30_19
Beijing|CN|39.9075|116.3972|11717|36|2_35
Karachi|PK|24.8608|67.0104|11624|56|9_5
Tianjin|CN|39.1422|117.1767|11090|36|2_56
Guangzhou|CN|23.1167|113.2500|11071|36|2_22
Delhi|IN|28.6519|77.2315|10928|42|4_37
Moscow|RU|55.7522|37.6156|10381|94|19_0
Shenzhen|CN|22.5455|114.0683|10358|36|2_19
Dhaka|BD|23.7104|90.4074|10356|35|1_46
Wuhan|CN|30.5833|114.2667|9785|36|2_26
Taipei|TW|25.0478|121.5319|7872|61|9_16
Kinshasa|CD|-4.3276|15.3136|7786|3|0_4
Lima|PE|-12.0432|-77.0282|7737|189|32_28
Cairo|EG|30.0626|31.2497|7735|120|22_18
Bogotá|CO|4.6097|-74.0817|7674|187|32_21
Chongqing|CN|29.5628|106.5528|7458|36|2_12
Chengdu|CN|30.6667|104.0667|7416|36|2_3
Baghdad|IQ|33.3406|44.4009|7216|122|23_6
Nanjing|CN|32.0617|118.7778|7165|36|2_51
Tehran|IR|35.6944|51.4215|7153|123|23_27
Hong Kong|HK|22.2783|114.1747|7013|38|3_7
Xi’an|CN|34.2583|108.9286|6501|36|2_13
Shenyang|CN|41.7922|123.4328|6256|36|2_59
Hangzhou|CN|30.2936|120.1614|6242|36|2_41
Rio de Janeiro|BR|-22.9064|-43.1822|6024|178|31_36
Harbin|CN|45.7500|126.6500|5879|36|3_0
Tai’an|CN|36.1853|117.1200|5499|36|2_54
Suzhou|CN|31.3041|120.5954|5346|36|2_45
Shantou|CN|23.3681|116.7148|5329|36|2_23
Bengaluru|IN|12.9719|77.5937|5104|42|4_9
Saint Petersburg|RU|59.9386|30.3141|5028|94|18_11
Santiago|CL|-33.4569|-70.6483|4837|186|32_10
Kolkata|IN|22.5626|88.3630|4631|42|5_10
Yangon|MM|16.8053|96.1561|4478|51|8_18
Jinan|CN|36.6683|116.9972|4336|36|2_33
Chennai|IN|13.0878|80.2785|4328|42|4_10
Zhengzhou|CN|34.7578|113.6486|4254|36|2_29
Melbourne|AU|-37.8140|144.9633|4246|166|30_5
Changchun|CN|43.8800|125.3228|4193|36|2_60
Dalian|CN|38.9122|121.6022|4088|36|2_55
Chittagong|BD|22.3384|91.8317|3920|35|1_43
Kunming|CN|25.0389|102.7183|3855|36|2_1
Busan|KR|35.1017|129.0300|3679|47|8_6
Abidjan|CI|5.3544|-4.0017|3677|7|0_11
Kano|NG|12.0001|8.5167|3626|23|1_17
Foshan|CN|23.0268|113.1315|3600|36|2_21
Yokohama|JP|35.4333|139.6500|3574|43|6_18
Ibadan|NG|7.3776|3.9059|3565|23|1_12
Singapore|SG|1.2897|103.8501|3548|57|9_8
Wuxi|CN|31.5689|120.2886|3544|36|2_47
Ankara|TR|39.9199|32.8543|3517|130|24_19
Tianshui|CN|34.5795|105.7424|3500|36|2_14
Ningbo|CN|29.8782|121.5494|3492|36|2_40
Ho Chi Minh City|VN|10.8230|106.6296|3467|63|9_20
Hefei|CN|31.8639|117.2808|3310|36|2_50
Madrid|ES|40.4165|-3.7026|3256|74|12_13
Pyongyang|KP|39.0339|125.7543|3222|46|7_23
Casablanca|MA|33.5883|-7.6114|3145|16|0_30
Changsha|CN|28.1987|112.9709|3094|36|2_24
Kabul|AF|34.5281|69.1723|3044|32|1_40
Dubai|AE|25.0772|55.3093|2957|117|22_9
Pune|IN|18.5196|73.8554|2936|42|3_22
Sūrat|IN|21.1959|72.8302|2895|42|3_32
Shijiazhuang|CN|38.0414|114.4786|2835|36|2_34
Kanpur|IN|26.4652|80.3498|2823|42|4_27
Kyiv|UA|50.4547|30.5238|2798|114|21_19
Luanda|AO|-8.8368|13.2343|2776|0|0_0
Quezon City|PH|14.6488|121.0509|2762|55|9_0
Addis Ababa|ET|9.0250|38.7469|2758|11|0_21
Chicago|US|41.8500|-87.6500|2721|162|29_1
Salvador|BR|-12.9711|-38.5108|2712|183|31_54
Jaipur|IN|26.9196|75.7878|2712|42|4_29
Dar es Salaam|TZ|-6.8235|39.2695|2699|29|1_34
Lanzhou|CN|36.0570|103.8399|2628|36|2_4
Incheon|KR|37.4565|126.7052|2628|47|8_3
Basrah|IQ|30.5085|47.7804|2600|122|23_10
Toronto|CA|43.7001|-79.4163|2600|135|25_21
Osaka|JP|34.6937|135.5022|2592|43|6_1
Daegu|KR|35.8703|128.5911|2567|47|7_31
İzmir|TR|38.4127|27.1384|2501|130|24_17
Dakar|SN|14.6937|-17.4441|2476|26|1_26
Lucknow|IN|26.8393|80.9231|2472|42|4_28
Giza|EG|30.0094|31.2086|2443|120|22_17
Fortaleza|BR|-3.7172|-38.5431|2400|182|32_8
Cali|CO|3.4372|-76.5225|2393|187|32_12
Surabaya|ID|-7.2492|112.7508|2375|39|3_20
Belo Horizonte|BR|-19.9208|-43.9378|2373|178|31_49
Nanchang|CN|28.6840|115.8531|2358|36|2_25
Rome|IT|41.8919|12.5113|2319|82|15_11
Mashhad|IR|36.3156|59.5680|2307|123|24_0
Brooklyn|US|40.6501|-73.9496|2301|163|29_20
Houston|US|29.7633|-95.3633|2296|162|28_10
Queens|US|40.6815|-73.8365|2273|163|30_0
Nagoya|JP|35.1815|136.9064|2191|43|6_14
Havana|CU|23.1330|-82.3830|2164|138|25_30
Al Başrah al Qadīmah|IQ|30.5032|47.8151|2015|122|23_9
Almaty|KZ|43.2567|76.9286|2001|48|8_13
Medellín|CO|6.2518|-75.5636|2000|187|32_17
Tashkent|UZ|41.2647|69.2163|1978|62|9_19
Khartoum|SD|15.5518|32.5324|1975|25|1_22
Guayaquil|EC|-2.1962|-79.8862|1952|188|32_26
Ordos|CN|39.6086|109.7816|1941|36|2_15
Sanaa|YE|15.3547|44.2067|1937|131|25_9
Beirut|LB|33.8933|35.5016|1916|125|24_3
Sapporo|JP|43.0667|141.3500|1883|43|7_16
Bucharest|RO|44.4323|26.1063|1877|91|18_3
Conakry|GN|9.5350|-13.6878|1871|13|0_23
Indore|IN|22.7179|75.8333|1837|42|4_22
Iztapalapa|MX|19.3553|-99.0622|1816|149|26_24
Medan|ID|3.5833|98.6667|1751|39|3_8
Rawalpindi|PK|33.5973|73.0479|1743|56|9_6
Minsk|BY|53.9000|27.5667|1742|68|10_9
Budapest|HU|47.4984|19.0404|1741|79|15_4
Hamburg|DE|53.5507|9.9930|1739|71|12_5
Curitiba|BR|-25.4278|-49.2731|1718|178|31_9
Warsaw|PL|52.2298|21.0118|1702|89|17_8
Vienna|AT|48.2085|16.3721|1691|65|10_0
Rabat|MA|34.0132|-6.8326|1656|16|0_32
Barcelona|ES|41.3888|2.1590|1622|74|13_5
Aleppo|SY|36.2012|37.1612|1602|129|24_11
Kunshan|CN|31.3776|120.9543|1600|36|2_46
Manila|PH|14.6042|120.9822|1600|55|8_40
Montréal|CA|45.5088|-73.5878|1600|135|25_25
Patna|IN|25.5941|85.1356|1600|42|5_7
Bhopal|IN|23.2547|77.4029|1600|42|4_24
Manaus|BR|-3.1019|-60.0250|1598|177|30_28
Xinyang|CN|32.1228|114.0656|1591|36|2_28
Kaduna|NG|10.5264|7.4388|1582|23|1_15
Phnom Penh|KH|11.5625|104.9160|1574|45|7_19
Damascus|SY|33.5102|36.2913|1569|129|24_7
Philadelphia|US|39.9523|-75.1638|1567|163|29_18
Phoenix|US|33.4484|-112.0740|1563|160|27_31
Isfahan|IR|32.6525|51.6746|1547|123|23_26
Ludhiāna|IN|30.9120|75.8538|1545|42|4_47
Harare|ZW|-17.8277|31.0534|1543|31|1_38
Kobe|JP|34.6913|135.1830|1528|43|6_0
Kaohsiung|TW|22.6163|120.3133|1520|61|9_12
Stockholm|SE|59.3294|18.0687|1515|111|21_10
Caloocan City|PH|14.6495|120.9679|1500|55|9_1
Guadalajara|MX|20.6668|-103.3918|1495|149|26_34
Manhattan|US|40.7834|-73.9663|1488|163|30_1
Asunción|PY|-25.2865|-57.6470|1482|190|32_36
Recife|BR|-8.0539|-34.8811|1478|185|32_3
Daejeon|KR|36.3491|127.3849|1475|47|7_32
San Antonio|US|29.4241|-98.4936|1470|162|28_8
Kota Bharu|MY|6.1236|102.2433|1460|53|8_28
Kyoto|JP|35.0211|135.7538|1460|43|6_12
Kuala Lumpur|MY|3.1412|101.6865|1454|53|8_25
Karaj|IR|35.8327|50.9915|1448|123|23_16
Kathmandu|NP|27.7017|85.3206|1442|54|8_29
Palembang|ID|-2.9167|104.7458|1442|39|3_9
Tirunelveli|IN|8.7274|77.6838|1436|42|4_1
Hanoi|VN|21.0245|105.8412|1431|58|9_23
Kharkiv|UA|49.9808|36.2527|1431|114|22_5
Agra|IN|27.1833|78.0167|1430|42|4_30
Córdoba|AR|-31.4135|-64.1810|1428|171|30_13
Tabriz|IR|38.0800|46.2919|1425|123|23_21
Novosibirsk|RU|55.0415|82.9346|1419|104|20_21
Gwangju|KR|35.1547|126.9156|1417|47|7_28
Bursa|TR|40.1956|29.0601|1413|130|24_20
Belém|BR|-1.4558|-48.5044|1408|181|31_34
San Diego|US|32.7157|-117.1647|1395|159|27_17
Fukuoka|JP|33.6000|130.4167|1392|43|5_22
The Bronx|US|40.8499|-73.8664|1385|163|30_2
Barranquilla|CO|10.9685|-74.7813|1380|187|32_24
Lubumbashi|CD|-11.6609|27.4794|1374|4|0_7
Porto Alegre|BR|-30.0328|-51.2302|1373|178|30_30
Tangerang|ID|-6.1781|106.6300|1372|39|3_16
Najafgarh|IN|28.6092|76.9798|1365|42|4_35
Kampala|UG|0.3163|32.5822|1353|30|1_35
Yekaterinburg|RU|56.8519|60.6122|1350|101|20_14
Khulna|BD|22.8098|89.5644|1342|35|1_44
Douala|CM|4.0483|9.7043|1338|8|0_14
Sharjah|AE|25.3374|55.4121|1324|117|22_10
Juárez|MX|31.7202|-106.4608|1321|148|26_18
Kawasaki|JP|35.5206|139.7172|1307|43|6_19
South Tangerang|ID|-6.2886|106.7179|1304|39|3_15
Dallas|US|32.7831|-96.8067|1300|162|28_14
Yaoundé|CM|3.8667|11.5167|1299|8|0_13
Bamako|ML|12.6500|-8.0000|1297|17|1_0
Nashik|IN|19.9973|73.7910|1289|42|3_30
Semarang|ID|-6.9931|110.4208|1288|39|3_14
Brazzaville|CG|-4.2661|15.2832|1285|6|0_10
Pimpri|IN|18.6229|73.8070|1285|42|3_23
Nizhny Novgorod|RU|56.3287|44.0020|1284|94|19_14
Amman|JO|31.9552|35.9450|1276|124|24_1
Belgrade|RS|44.8040|20.4651|1274|92|18_8
Montevideo|UY|-34.9033|-56.1882|1271|191|32_38
Kalyan|IN|19.2437|73.1355|1262|42|3_28
Thāne|IN|19.1970|72.9635|1262|42|3_25
Munich|DE|48.1374|11.5755|1260|71|11_14
Shiraz|IR|29.6103|52.5311|1250|123|23_24
Adana|TR|36.9862|35.3253|1249|130|24_28
Suwon|KR|37.2911|127.0089|1243|47|7_35
León de los Aldama|MX|21.1291|-101.6737|1239|149|26_37
Milan|IT|45.4643|9.1895|1237|82|16_1
Port-au-Prince|HT|18.5435|-72.3388|1235|143|26_11
Adelaide|AU|-34.9287|138.5986|1225|165|30_4
Meerut|IN|28.9800|77.7064|1223|42|4_42
Faridabad|IN|28.4112|77.3132|1220|42|4_34
Davao|PH|7.0731|125.6128|1213|55|9_2
Mandalay|MM|21.9747|96.0836|1208|51|8_19
Ghāziābād|IN|28.6654|77.4391|1199|42|4_38
Saitama|JP|35.9081|139.6566|1193|43|7_5
Maputo|MZ|-25.9655|32.5832|1192|20|1_4
Gustavo Adolfo Madero|MX|19.4939|-99.1107|1186|149|26_29
Fuzhou|CN|26.0614|119.3061|1180|36|2_38
Rājkot|IN|22.2916|70.7932|1177|42|3_33
Rosario|AR|-32.9468|-60.6393|1174|171|30_20
Guiyang|CN|26.5833|106.7167|1172|36|2_10
Guarulhos|BR|-23.4628|-46.5333|1170|178|31_22
Prague|CZ|50.0880|14.4208|1166|70|10_14
Varanasi|IN|25.3167|83.0104|1164|42|5_5
Batam|ID|1.1494|104.0249|1164|39|3_11
Sofia|BG|42.6975|23.3241|1153|67|10_5
Tripoli|LY|32.8874|13.1873|1151|15|0_25
Port Harcourt|NG|4.7774|7.0134|1149|23|1_8
Hiroshima|JP|34.4000|132.4500|1144|43|5_26
Zapopan|MX|20.7236|-103.3848|1142|149|26_36
Monterrey|MX|25.6751|-100.3185|1136|150|26_43
Samara|RU|53.2001|50.1500|1135|98|20_0
Omsk|RU|54.9924|73.3686|1129|102|20_18
Baku|AZ|40.3777|49.8920|1117|34|1_42
Maiduguri|NG|11.8469|13.1571|1112|23|1_18
Kazan|RU|55.7887|49.1221|1105|94|20_5
Yerevan|AM|40.1811|44.5136|1093|33|1_41
Amritsar|IN|31.6223|74.8753|1092|42|3_39
Ouagadougou|BF|12.3657|-1.5339|1087|1|0_1
Yono|JP|35.8833|139.6333|1078|43|7_3
Rostov-na-Donu|RU|47.2313|39.7233|1074|94|19_7
Allahābād|IN|25.4448|81.8432|1073|42|5_6
Gaziantep|TR|37.0594|37.3825|1066|130|24_29
Visakhapatnam|IN|17.6801|83.2016|1063|42|5_0
Sendai|JP|38.2667|140.8667|1063|43|7_14
Chelyabinsk|RU|55.1540|61.4291|1063|101|20_13
Tbilisi|GE|41.6941|44.8337|1049|37|3_6
Changshu City|CN|31.6461|120.7422|1048|36|2_48
Taichung|TW|24.1469|120.6839|1041|61|9_14
Ufa|RU|54.7431|55.9678|1033|101|20_8
Seongnam-si|KR|37.4386|127.1378|1032|47|8_2
Campinas|BR|-22.9056|-47.0608|1032|178|31_25
Hāora|IN|22.5769|88.3186|1028|42|5_11
San Jose|US|37.3394|-121.8950|1027|159|27_24
Donetsk|UA|48.0230|37.8022|1025|114|22_2
Dublin|IE|53.3331|-6.2489|1024|80|15_5
Calgary|CA|51.0501|-114.0853|1020|133|25_14
Brussels|BE|50.8505|4.3488|1019|66|10_1
Aurangabad|IN|19.8776|75.3423|1016|42|4_17
Volgograd|RU|48.7194|44.5018|1011|95|19_8
Nova Iguaçu|BR|-22.7592|-43.4511|1002|178|31_41
Odessa|UA|46.4775|30.7326|1002|114|21_15
Kitakyushu|JP|33.8518|130.8503|998|43|5_24
Solāpur|IN|17.6715|75.9104|997|42|4_14
Guatemala City|GT|14.6407|-90.5133|995|141|26_7
Benxi|CN|41.2886|123.7650|988|36|2_58
Birmingham|GB|52.4814|-1.8998|984|77|14_10
Perm|RU|58.0105|56.2502|982|101|20_11
Zaria|NG|11.1113|7.7227|975|23|1_16
Managua|NI|12.1328|-86.2504|973|154|27_12
Fès|MA|34.0331|-5.0003|965|16|0_33
Köln|DE|50.9333|6.9500|963|71|11_4
Ulsan|KR|35.5372|129.3167|963|47|8_7
Chandigarh|IN|30.7363|76.7884|961|42|4_46
Naples|IT|40.8522|14.2681|959|82|15_10
Maceió|BR|-9.6658|-35.7353|955|184|32_2
Cartagena|CO|10.3997|-75.5144|952|187|32_19
Changzhou|CN|31.7736|119.9540|949|36|2_49
Erbil|IQ|36.1833|44.0119|933|122|23_8
Austin|US|30.2672|-97.7431|932|162|28_11
Krasnoyarsk|RU|56.0184|92.8672|927|107|21_1
Jodhpur|IN|26.2684|73.0059|921|42|3_36
Chiba|JP|35.6000|140.1167|920|43|6_21
São Luís|BR|-2.5297|-44.3028|917|182|31_53
Sale|MA|34.0531|-6.7985|903|16|0_34
Cochabamba|BO|-17.3895|-66.1568|900|175|30_25
Abobo|CI|5.4161|-4.0159|900|7|0_12
Kaifeng|CN|34.7986|114.3074|900|36|2_30
Bishkek|KG|42.8700|74.5900|900|44|7_18
Abū Ghurayb|IQ|33.3056|44.1848|900|122|23_5
Qom|IR|34.6401|50.8764|900|123|23_14
Guwahati|IN|26.1844|91.7458|899|42|5_14
Gwalior|IN|26.2298|78.1734|882|42|4_26
Klang|MY|3.0367|101.4433|880|53|8_22
Mendoza|AR|-32.8908|-68.8272|877|169|30_11
Konya|TR|37.8713|32.4846|876|130|24_15
Pikine|SN|14.7646|-17.3907|874|26|1_27
Turin|IT|45.0705|7.6868|870|82|15_8
Jacksonville|US|30.3322|-81.6556|868|163|29_4
Wenzhou|CN|27.9994|120.6668|866|36|2_39
San Francisco|US|37.7749|-122.4194|865|159|27_25
Liverpool|GB|53.4106|-2.9779|864|77|14_14
Saratov|RU|51.5406|46.0086|864|97|19_21
Rohini|IN|28.7432|77.0678|860|42|4_39
Tegucigalpa|HN|14.0818|-87.2068|851|142|26_8
Bucheon-si|KR|37.4989|126.7831|851|47|8_5
Columbus|US|39.9612|-82.9988|850|163|29_8
Voronezh|RU|51.6720|39.1843|849|94|19_10
Ranchi|IN|23.3432|85.3094|846|42|5_3
Ulan Bator|MN|47.9077|106.8832|845|52|8_20
Arequipa|PE|-16.3989|-71.5350|841|189|32_33
Zhabei|CN|31.2586|121.4597|840|36|2_44
Marrakesh|MA|31.6342|-7.9999|839|16|0_29
Denpasar|ID|-8.6500|115.2167|835|41|3_19
Kampung Baru Subang|MY|3.1500|101.5333|834|53|8_26
Fort Worth|US|32.7254|-97.3208|833|162|28_12
Charlotte|US|35.2271|-80.8431|827|163|29_13
Duque de Caxias|BR|-22.7856|-43.3117|818|178|31_39
Valencia|ES|39.4697|-0.3774|814|74|13_3
La Paz|BO|-16.5000|-68.1500|813|175|30_26
Ottawa|CA|45.4112|-75.6981|812|135|25_24
Chihuahua|MX|28.6353|-106.0889|809|146|26_16
Nanning|CN|22.8167|108.3167|804|36|2_7
Jerusalem|IL|31.7690|35.2163|801|121|22_23
Bandar Lampung|ID|-5.4292|105.2611|800|39|3_17
Narela|IN|28.8527|77.0929|800|42|4_40
Mombasa|KE|-4.0547|39.6636|800|14|0_24
Muscat|OM|23.5841|58.4078|797|126|24_4
Zaporizhia|UA|47.8229|35.1903|796|116|22_0
Marseille|FR|43.2970|5.3811|795|76|13_12
Zarqa|JO|32.0727|36.0880|793|124|24_2
Jalandhar|IN|31.3256|75.5792|785|42|4_48
Thiruvananthapuram|IN|8.4855|76.9492|784|42|4_0
Sakai|JP|34.5833|135.4667|782|43|5_32
Anyang|CN|36.0960|114.3828|781|36|2_32
San Miguel de Tucumán|AR|-26.8241|-65.2226|781|172|30_15
Cotonou|BJ|6.3654|2.4183|780|2|0_2
Salem|IN|11.6538|78.1554|778|42|4_8
Mérida|MX|20.9754|-89.6170|778|152|27_10
Tiruchirappalli|IN|10.8155|78.6965|775|42|4_5
Homs|SY|34.7268|36.7234|775|129|24_8
Hohhot|CN|40.8106|111.6522|774|36|2_37
Niamey|NE|13.5137|2.1098|774|22|1_7
Tainan|TW|22.9908|120.2133|771|61|9_13
Łódź|PL|51.7706|19.4739|769|89|17_3
Xining|CN|36.6255|101.7574|768|36|2_5
Kota|IN|25.1825|75.8391|763|42|4_25
Natal|BR|-5.7950|-35.2094|763|182|32_7
Antalya|TR|36.9081|30.6956|758|130|24_13
Kraków|PL|50.0614|19.9366|755|89|17_0
Alīgarh|IN|27.8815|78.0746|753|42|4_32
Da Nang|VN|16.0678|108.2208|752|63|9_21
Lomé|TG|6.1287|1.2215|750|28|1_31
Trujillo|PE|-8.1160|-79.0300|747|189|32_30
Bareilly|IN|28.3668|79.4317|745|42|4_33
Kigali|RW|-1.9500|30.0588|745|24|1_19
Teresina|BR|-5.0892|-42.8019|745|182|31_52
Xinxiang|CN|35.1903|113.8015|744|36|2_31
São Bernardo do Campo|BR|-23.6939|-46.5650|743|178|31_13
Riga|LV|56.9460|24.1059|743|84|16_7
Amsterdam|NL|52.3740|4.8897|742|87|16_12
Oyo|NG|7.8526|3.9312|736|23|1_14
Nottingham|GB|52.9536|-1.1505|730|77|14_11
Campo Grande|BR|-20.4428|-54.6464|729|179|31_4
Ashgabat|TM|37.9500|58.3833|728|60|9_11
Álvaro Obregón|MX|19.3587|-99.2033|727|149|26_25
Bağcılar|TR|41.0390|28.8567|724|130|24_25
San Luis Potosí|MX|22.1498|-100.9792|723|149|26_39
Aguascalientes|MX|21.8823|-102.2826|722|149|26_38
N'Djamena|TD|12.1067|15.0444|721|27|1_30
Lviv|UA|49.8383|24.0232|718|114|21_14
Hermosillo|MX|29.1026|-110.9773|715|147|26_17
Edmonton|CA|53.5501|-113.4687|712|133|25_15
Jeonju|KR|35.8219|127.1489|711|47|7_30
Saltillo|MX|25.4232|-101.0053|710|150|26_41
Bhiwandi|IN|19.3002|73.0588|707|42|3_29
Sevilla|ES|37.3828|-5.9732|703|74|12_11
Tol’yatti|RU|53.5303|49.3461|703|98|20_2
Shizuoka|JP|34.9833|138.3833|702|43|6_11
Santo Domingo Oeste|DO|18.5000|-70.0000|701|140|26_4
Rājshāhi|BD|24.3740|88.6011|700|35|1_48
Santo Domingo Este|DO|18.4885|-69.8571|700|140|26_3
Bulawayo|ZW|-20.1500|28.5833|699|31|1_36
Zagreb|HR|45.8144|15.9780|699|78|15_3
Agadir|MA|30.4202|-9.5982|698|16|0_28
La Plata|AR|-34.9215|-57.9545|694|174|30_18
Zhangjiakou|CN|40.8100|114.8794|693|36|2_36
Zigong|CN|29.3416|104.7769|690|36|2_2
Mexicali|MX|32.6278|-115.4545|690|144|26_13
Enugu|NG|6.4413|7.4988|689|23|1_9
Tangier|MA|35.7673|-5.7998|688|16|0_37
Sheffield|GB|53.3830|-1.4659|685|77|14_13
Seattle|US|47.6062|-122.3321|684|159|27_29
Denver|US|39.7392|-104.9847|683|161|28_6
El Paso|US|31.7587|-106.4869|681|161|28_0
Kumamoto|JP|32.8059|130.6918|680|43|5_19
Raipur|IN|21.2333|81.6333|680|42|5_2
Dushanbe|TJ|38.5358|68.7790|679|59|9_10
Osasco|BR|-23.5325|-46.7917|678|178|31_17
Detroit|US|42.3314|-83.0457|677|164|29_10
Culiacán|MX|24.7903|-107.3878|676|145|26_15
Zaragoza|ES|41.6561|-0.8773|674|74|13_6
Gorakhpur|IN|26.7663|83.3689|674|42|5_9
Guadalupe|MX|25.6768|-100.2565|674|150|27_0
Mississauga|CA|43.5789|-79.6583|669|135|25_18
Boston|US|42.3584|-71.0598|667|163|30_3
Mudanjiang|CN|44.5833|129.6000|666|36|3_2
Santo André|BR|-23.6639|-46.5383|662|178|31_16
Nouakchott|MR|18.0858|-15.9785|661|18|1_1
Pointe-Noire|CG|-4.7761|11.8635|659|6|0_9
Memphis|US|35.1495|-90.0490|656|162|28_23
Kryvyi Rih|UA|47.9097|33.3804|652|114|22_1
João Pessoa|BR|-7.1150|-34.8631|651|182|32_6
Ansan-si|KR|37.3236|126.8219|651|47|8_0
Benghazi|LY|32.1149|20.0686|651|15|0_26
Frankfurt|DE|50.1155|8.6842|650|71|11_2
Krasnodar|RU|45.0448|38.9760|650|94|18_14
Guilin|CN|25.2819|110.2864|649|36|2_9
Palermo|IT|38.1320|13.3356|648|82|15_9
Colombo|LK|6.9355|79.8487|648|50|8_16
Lilongwe|MW|-13.9669|33.7873|647|19|1_3
Oran|DZ|35.6991|-0.6359|646|10|0_18
Diyarbakır|TR|37.9136|40.2172|645|130|25_4
Taguig|PH|14.5243|121.0792|644|55|8_36
New South Memphis|US|35.0868|-90.0568|642|162|28_22
Ulyanovsk|RU|54.3282|48.3866|641|99|20_4
Okayama|JP|34.6500|133.9333|640|43|5_29
Yogyakarta|ID|-7.8014|110.3647|637|39|3_12
North York|CA|43.7668|-79.4163|636|135|25_22
Chisinau|MD|47.0056|28.8575|636|85|16_8
Wrocław|PL|51.1000|17.0333|635|89|17_2
Cheongju-si|KR|36.6372|127.4897|635|47|7_33
Anyang-si|KR|37.3925|126.9269|634|47|8_1
Tébessa|DZ|35.4042|8.1242|634|10|0_19
Zhenjiang|CN|32.2109|119.4551|633|36|2_52
Portland|US|45.5234|-122.6762|632|159|27_28
Winnipeg|CA|49.8844|-97.1470|632|134|25_16
Oklahoma City|US|35.4676|-97.5164|631|162|28_15
Izhevsk|RU|56.8498|53.2045|631|98|20_10
Cancún|MX|21.1743|-86.8466|628|153|27_11
Contagem|BR|-19.9317|-44.0536|627|178|31_48
Santiago de Querétaro|MX|20.5881|-100.3881|626|149|26_32
Djibouti|DJ|11.5890|43.1450|624|9|0_17
Las Vegas|US|36.1750|-115.1372|624|159|27_32
Baltimore|US|39.2904|-76.6122|622|163|29_17
Kermanshah|IR|34.3142|47.0650|621|123|23_13
Coyoacán|MX|19.3467|-99.1617|620|149|26_23
Ribeirão Preto|BR|-21.1775|-47.8103|620|178|31_28
Al Ḩudaydah|YE|14.7978|42.9545|618|131|25_8
Pasig City|PH|14.5869|121.0614|617|55|8_39
Bristol|GB|51.4552|-2.5966|617|77|14_6
Haikou|CN|20.0458|110.3417|616|36|2_6
Ta‘izz|YE|13.5795|44.0209|615|131|25_7
São José dos Campos|BR|-23.1794|-45.8869|614|178|31_24
Santa María Chimalhuacán|MX|19.4215|-98.9504|612|149|27_6
Borivli|IN|19.2350|72.8598|610|42|3_27
Torreón|MX|25.5439|-103.4190|609|150|26_42
Yaroslavl|RU|57.6299|39.8737|607|94|19_16
Hamamatsu|JP|34.7000|137.7333|605|43|6_2
Cochin|IN|9.9399|76.2602|605|42|4_3
Amrāvati|IN|20.9333|77.7500|604|42|4_20
Abu Dhabi|AE|24.4512|54.3970|603|117|22_8
Haiphong|VN|20.8648|106.6834|603|58|9_22
Washington|US|38.8951|-77.0364|602|163|29_16
Islamabad|PK|33.7215|73.0433|602|56|9_7
Kirkuk|IQ|35.4681|44.3922|601|122|23_7
Milwaukee|US|43.0389|-87.9065|600|162|29_2
Vancouver|CA|49.2497|-123.1193|600|132|25_12
Scarborough|CA|43.7722|-79.2567|600|135|25_23
Barnaul|RU|53.3606|83.7636|600|103|20_20
Rotterdam|NL|51.9225|4.4792|598|87|16_10
Morelia|MX|19.7008|-101.1844|598|149|26_30
Rasht|IR|37.2761|49.5886|595|123|23_19
Essen|DE|51.4566|7.0123|593|71|11_8
Kayseri|TR|38.7322|35.4853|593|130|25_1
Glasgow|GB|55.8651|-4.2576|592|77|14_4
Las Piñas|PH|14.4506|120.9828|590|55|8_34
Stuttgart|DE|48.7823|9.1770|590|71|12_0
Reynosa|MX|26.0806|-98.2883|589|151|27_9
Dortmund|DE|51.5149|7.4660|588|71|11_11
Vladivostok|RU|43.1056|131.8735|587|110|21_5
Irkutsk|RU|52.2978|104.2964|587|108|21_2
Blantyre|MW|-15.7850|35.0085|585|19|1_2
Genoa|IT|44.4048|8.9444|580|82|15_7
Cuttack|IN|20.4650|85.8793|580|42|5_1
Oslo|NO|59.9127|10.7461|580|88|16_14
Hachiōji|JP|35.6558|139.3239|579|43|6_22
Khabarovsk|RU|48.4827|135.0838|579|110|21_7
Khabarovsk Vtoroy|RU|48.4378|135.1333|578|110|21_6
Libreville|GA|0.3924|9.4536|578|12|0_22
Kerman|IR|30.2832|57.0788|578|123|23_29
Chiclayo|PE|-6.7714|-79.8409|577|189|32_31
Orūmīyeh|IR|37.5527|45.0761|577|123|23_20
Bahçelievler|TR|41.0023|28.8598|577|130|24_23
Bengbu|CN|32.9408|117.3608|577|36|2_53
Bīkaner|IN|28.0176|73.3149|576|42|3_38
Tlaquepaque|MX|20.6409|-103.2933|576|149|26_33
Tlalpan|MX|19.2951|-99.1621|575|149|26_22
Umraniye|TR|41.0164|29.1248|573|130|24_24
Düsseldorf|DE|51.2217|6.7762|573|71|11_5
Göteborg|SE|57.7072|11.9668|573|111|21_9
Bucaramanga|CO|7.1254|-73.1198|572|187|32_22
Poznań|PL|52.4069|16.9299|570|89|17_4
Málaga|ES|36.7202|-4.4203|568|74|12_9
Nyala|SD|12.0489|24.8807|566|25|1_20
Uberlândia|BR|-18.9186|-48.2772|564|178|31_31
Albuquerque|US|35.0845|-106.6511|559|161|28_2
Hamhŭng|KP|39.9183|127.5364|559|46|7_24
Sorocaba|BR|-23.5017|-47.4581|559|178|31_20
Helsinki|FI|60.1695|24.9354|558|75|13_8
Santiago de Cuba|CU|20.0208|-75.8267|556|138|26_0
Kagoshima|JP|31.5667|130.5500|555|43|5_16
Surakarta|ID|-7.5561|110.8317|555|39|3_13
Mar del Plata|AR|-38.0004|-57.5562|554|174|30_17
Zahedan|IR|29.4963|60.8629|552|123|23_28
Aden|YE|12.7794|45.0367|551|131|25_10
Nanded|IN|19.1602|77.3150|551|42|4_16
Changwon|KR|35.2281|128.6811|550|47|7_29
Pristina|XK|42.6727|21.1669|550|92|22_7
Jiamusi|CN|46.7993|130.3163|550|36|3_4
Bremen|DE|53.0758|8.8072|547|71|11_13
Bangui|CF|4.3612|18.5550|542|5|0_8
Vilnius|LT|54.6892|25.2798|542|83|16_5
Novokuznetsk|RU|53.7557|87.1099|540|105|21_0
Port Said|EG|31.2653|32.3019|538|120|22_20
Mersin|TR|36.8120|34.6389|538|130|24_27
Tuxtla|MX|16.7597|-93.1131|537|149|27_3
Ebute Ikorodu|NG|6.6009|3.4882|536|23|1_11
Jiangmen|CN|22.5833|113.0833|532|36|2_20
Tucson|US|32.2217|-110.9265|532|160|28_1
Nashville|US|36.1659|-86.7844|531|162|29_7
Guntur|IN|16.2997|80.4573|531|42|4_13
Touba|SN|14.8500|-15.8833|529|26|1_29
Québec|CA|46.8123|-71.2145|529|135|25_27
Hamadān|IR|34.7992|48.5146|528|123|23_15
San Salvador|SV|13.6893|-89.1872|526|157|27_15
Dehra Dūn|IN|30.3244|78.0339|522|42|4_44
Cuiabá|BR|-15.5961|-56.0967|522|180|31_5
Petaling Jaya|MY|3.1073|101.6067|521|53|8_24
Ryazan’|RU|54.6269|39.6916|520|94|19_12
Fresno|US|36.7477|-119.7724|520|159|27_23
Hamilton|CA|43.2501|-79.8496|520|135|25_17
Tyumen|RU|57.1522|65.5272|519|101|20_17
Victoria de Durango|MX|24.0203|-104.6576|519|150|26_40
Ajmer|IN|26.4521|74.6387|518|42|3_37
Lisbon|PT|38.7167|-9.1333|518|90|18_0
Ulhasnagar|IN|19.2167|73.1500|517|42|3_26
Kolhāpur|IN|16.6956|74.2317|516|42|3_21
Lipetsk|RU|52.6031|39.5708|516|94|19_11
Siliguri|IN|26.7100|88.4285|516|42|5_15
Hannover|DE|52.3705|9.7332|515|71|12_4
Eskişehir|TR|39.7767|30.5206|515|130|24_18
Salta|AR|-24.7859|-65.4117|513|173|30_16
Penza|RU|53.2007|45.0046|513|94|20_1
Mykolayiv|UA|46.9659|31.9974|511|114|21_17
Aparecida de Goiânia|BR|-16.8233|-49.2439|511|178|31_32
Puente Alto|CL|-33.6117|-70.5758|510|186|32_9
Makati City|PH|14.5503|121.0327|510|55|8_38
Naberezhnyye Chelny|RU|55.7255|52.4112|510|94|20_9
Niigata|JP|37.8864|139.0059|505|43|7_13
Karol Bāgh|IN|28.6514|77.1907|505|42|4_36
Leipzig|DE|51.3396|12.3713|505|71|12_3
Kalininskiy|RU|59.9967|30.3899|505|94|18_13
Duisburg|DE|51.4325|6.7652|504|71|11_7
Arāk|IR|34.0949|49.6981|504|123|23_12
Astrakhan|RU|46.3497|48.0408|503|96|19_20
Zhuhai|CN|22.2769|113.5678|501|36|2_17
Pohang|KR|36.0292|129.3648|500|47|8_8
Nürnberg|DE|49.4542|11.0775|499|71|12_1
Makhachkala|RU|42.9764|47.5024|498|94|19_19
Sacramento|US|38.5816|-121.4944|491|159|27_27
Aracaju|BR|-10.9111|-37.0717|490|184|32_1
Ajman City|AE|25.4018|55.4788|490|117|22_11
Port Sudan|SD|19.6175|37.2164|490|25|1_25
Santa Fe|AR|-31.6488|-60.7087|490|171|30_21
San Pedro Sula|HN|15.5042|-88.0250|489|142|26_9
Toluca|MX|19.2879|-99.6532|489|149|26_21
Suez|EG|29.9737|32.5263|488|120|22_16
Dresden|DE|51.0509|13.7383|487|71|12_2
Tomsk|RU|56.4977|84.9744|486|106|20_23
Masina|CD|-4.3836|15.3914|485|3|0_3
Najaf|IQ|32.0259|44.3462|483|122|23_3
Feira de Santana|BR|-12.2667|-38.9667|482|183|32_0
Shah Alam|MY|3.0851|101.5328|482|53|8_23
Mariupol|UA|47.0951|37.5413|482|114|21_22
Himeji|JP|34.8167|134.7000|481|43|5_30
Homyel'|BY|52.4345|30.9754|481|68|10_8
Yazd|IR|31.8972|54.3675|478|123|23_25
Kemerovo|RU|55.3333|86.0833|477|105|20_22
Kansas City|US|39.0997|-94.5786|475|162|28_18
Skopje|MK|41.9965|21.4314|475|86|16_9
The Hague|NL|52.0767|4.2986|474|87|16_11
Long Beach|US|33.7670|-118.1892|474|159|27_19
Mixco|GT|14.6308|-90.6071|473|141|26_6
Lyon|FR|45.7485|4.8467|472|76|14_0
Londrina|BR|-23.3103|-51.1628|472|178|31_3
Mesa|US|33.4223|-111.8226|472|160|27_30
Matsudo|JP|35.7799|139.9014|470|43|6_23
Juiz de Fora|BR|-21.7642|-43.3503|470|178|31_42
Nishinomiya-hama|JP|34.7156|135.3320|469|43|6_3
Tula|RU|54.1961|37.6182|469|94|18_19
Staten Island|US|40.5623|-74.1399|469|163|29_19
Kawaguchi|JP|35.8052|139.7107|469|43|7_1
Zunyi|CN|27.6867|106.9072|466|36|2_11
Jiaxing|CN|30.7522|120.7500|466|36|2_42
Belford Roxo|BR|-22.7642|-43.3994|466|178|31_40
Jammu|IN|32.7357|74.8691|466|42|3_40
Edinburgh|GB|55.9521|-3.1965|465|77|14_5
Atlanta|US|33.7490|-84.3880|464|163|29_6
Xiangyang|CN|32.0422|112.1448|463|36|2_27
Gdańsk|PL|54.3523|18.6491|462|89|17_6
Joinville|BR|-26.3044|-48.8456|461|178|31_8
Ḩamāh|SY|35.1318|36.7578|461|129|24_9
Kurnool|IN|15.8289|78.0360|460|42|4_12
Antwerpen|BE|51.2205|4.4003|460|66|10_3
Kanazawa|JP|36.6000|136.6167|459|43|7_8
Karabağlar|TR|38.3740|27.1352|458|130|24_16
Zamboanga|PH|6.9103|122.0739|458|55|8_30
Kirov|RU|58.5966|49.6601|457|100|20_7
Ujjain|IN|23.1824|75.7764|457|42|4_23
Colorado Springs|US|38.8339|-104.8214|457|161|28_4
Niterói|BR|-22.8833|-43.1036|456|178|31_37
Tabuk|SA|28.3998|36.5715|455|128|24_6
Pontianak|ID|-0.0319|109.3250|455|40|3_18
Leeds|GB|53.7965|-1.5478|455|77|15_1
Namp’o|KP|38.7375|125.4078|455|46|7_22
São João de Meriti|BR|-22.8039|-43.3722|455|178|31_38
Virginia Beach|US|36.8529|-75.9780|453|163|29_15
Luhansk|UA|48.5671|39.3171|452|114|22_6
Karagandy|KZ|49.8019|73.1021|452|48|8_11
Raleigh|US|35.7721|-78.6386|451|163|29_14
Constantine|DZ|36.3650|6.6147|450|10|0_20
Muratpaşa|TR|36.8916|30.7650|450|130|24_12
Utsunomiya|JP|36.5667|139.8833|450|43|7_7
Matamoros|MX|25.8797|-97.5042|450|151|27_8
Şanlıurfa|TR|37.1671|38.7939|450|130|24_30
Ōita|JP|33.2333|131.6000|449|43|5_20
Cardiff|GB|51.4800|-3.1800|447|77|14_3
San Juan|AR|-31.5375|-68.5364|447|170|30_12
Cheboksary|RU|56.1322|47.2519|447|94|20_6
Cagayan de Oro|PH|8.4822|124.6472|445|55|9_4
Omaha|US|41.2563|-95.9404|444|162|28_19
Matsuyama|JP|33.8392|132.7657|443|43|5_23
San Nicolás de los Garza|MX|25.7417|-100.3022|443|150|27_1
Amagasaki|JP|34.7167|135.4167|442|43|6_4
Carrefour|HT|18.5411|-72.3992|442|143|26_10
Shyamnagar|IN|22.8333|88.3667|442|42|5_13
Dasmariñas|PH|14.3294|120.9367|442|55|8_33
Malatya|TR|38.3502|38.3167|442|130|25_0
Miami|US|25.7743|-80.1937|441|163|29_11
Pereira|CO|4.8133|-75.6961|440|187|32_15
Kozhikode|IN|11.2480|75.7804|440|42|4_7
Mawlamyine|MM|16.4905|97.6282|439|51|8_17
Iquitos|PE|-3.7491|-73.2538|438|189|32_35
Kurashiki|JP|34.5833|133.7667|438|43|5_28
Sultangazi|TR|41.1065|28.8685|437|130|24_26
Garoua|CM|9.3014|13.3977|437|8|0_16
Murcia|ES|37.9870|-1.1300|437|74|13_1
Mwanza|TZ|-2.5167|32.9000|437|29|1_32
Mālegaon|IN|20.5497|74.5346|435|42|3_31
Kaliningrad|RU|54.7065|20.5110|435|93|18_9
Karbala|IQ|32.6160|44.0249|434|122|23_4
Masan|KR|35.1272|126.8315|434|47|7_27
Ananindeua|BR|-1.3656|-48.3722|434|181|31_35
Brampton|CA|43.6834|-79.7663|434|135|25_20
Toulouse|FR|43.6043|1.4437|433|76|13_9
Namangan|UZ|40.9983|71.6726|432|62|9_18
Santa Marta|CO|11.2408|-74.1990|432|187|32_25
Venustiano Carranza|MX|19.4436|-99.1050|431|149|26_27
Jalgaon|IN|21.0029|75.5660|429|42|4_21
Yokosuka|JP|35.2836|139.6672|429|43|6_15
Akola|IN|20.7096|76.9981|429|42|4_19
Veracruz|MX|19.1809|-96.1429|428|149|27_4
Bryansk|RU|53.2521|34.3717|427|94|18_18
Maltepe|TR|40.9357|29.1551|427|130|24_21
Xalapa de Enríquez|MX|19.5312|-96.9159|425|149|27_7
Ado-Ekiti|NG|7.6233|5.2209|424|23|1_13
Bratislava|SK|48.1482|17.1067|424|113|21_12
Gaya|IN|24.7969|85.0038|424|42|5_4
Udaipur|IN|24.5858|73.7135|423|42|3_34
Likasi|CD|-10.9830|26.7384|422|4|0_5
Luxor|EG|25.6989|32.6421|422|120|22_15
Ibagué|CO|4.4389|-75.2322|422|187|32_13
Ivanovo|RU|56.9972|40.9714|421|94|19_15
Erzurum|TR|39.9086|41.2769|421|130|25_6
Jambi City|ID|-1.6000|103.6167|420|39|3_10
Oakland|US|37.8044|-122.2708|419|159|27_26
San Juan|PR|18.4663|-66.1057|418|156|27_14
Kolwezi|CD|-10.7148|25.4667|418|4|0_6
Auckland|NZ|-36.8485|174.7635|418|168|30_10
Pasay|PH|14.5375|121.0014|417|55|8_37
Sevastopol|UA|44.6080|33.5213|416|115|21_20
Azcapotzalco|MX|19.4870|-99.1859|415|149|26_28
Shymkent|KZ|42.3000|69.6000|414|48|8_9
Magnitogorsk|RU|53.4186|59.0472|413|101|20_12
Florianópolis|BR|-27.5967|-48.5492|413|178|31_7
Wandsbek|DE|53.5833|10.0831|411|71|12_6
Santos|BR|-23.9608|-46.3336|411|178|31_12
Minneapolis|US|44.9800|-93.2638|411|162|28_20
Ardabīl|IR|38.2498|48.2933|411|123|23_22
Nagasaki|JP|32.7500|129.8833|410|43|5_18
Kursk|RU|51.7373|36.1874|409|94|18_16
Jeju City|KR|33.5097|126.5219|408|47|7_26
Xochimilco|MX|19.2547|-99.1036|408|149|26_20
Szczecin|PL|53.4289|14.5530|408|89|16_15
Villa Nueva|GT|14.5251|-90.5854|407|141|26_5
Ribeirão das Neves|BR|-19.7669|-44.0867|407|178|31_50
Hirakata|JP|34.8135|135.6491|406|43|6_8
Oujda-Angad|MA|34.6814|-1.9086|405|16|0_38
Tanda|EG|30.7885|31.0019|405|120|22_19
Nellore|IN|14.4499|79.9870|404|42|4_11
Hsinchu|TW|24.8036|120.9686|404|61|9_15
Jixi|CN|45.3011|130.9572|404|36|3_3
Tulsa|US|36.1540|-95.9928|404|162|28_16
Kassala|SD|15.4510|36.4000|401|25|1_24
Palma|ES|39.5694|2.6502|401|74|13_4
Tver|RU|56.8584|35.9006|400|94|19_1
Machida|JP|35.5403|139.4508|400|43|6_20
Yangjiang|CN|21.8556|111.9627|400|36|2_16
Khmelnytskyi|UA|49.4216|26.9965|398|114|21_13
Gifu-shi|JP|35.4229|136.7604|398|43|6_17
Tiruppur|IN|11.1154|77.3546|398|42|4_6
Keelung|TW|25.1283|121.7419|398|61|9_17
Manchester|GB|53.4809|-2.2374|396|77|14_15
Surrey|CA|49.1063|-122.8251|395|132|25_13
Vila Velha|BR|-20.3297|-40.2925|395|178|31_44
Fujisawa|JP|35.3493|139.4767|395|43|6_16
Kollam|IN|8.8811|76.5847|394|42|4_2
Serra|BR|-20.1286|-40.3078|394|178|31_46
Samsun|TR|41.2798|36.3361|394|130|25_2
Tallinn|EE|59.4370|24.7535|394|72|12_7
Bamenda|CM|5.9597|10.1460|394|8|0_15
Bello|CO|6.3373|-75.5580|393|187|32_18
Kandahār|AF|31.6133|65.7101|391|32|1_39
Diadema|BR|-23.6861|-46.6228|391|178|31_14
Wichita|US|37.6922|-97.3375|390|162|28_17
New Orleans|US|29.9547|-90.0751|390|162|28_21
Comilla|BD|23.4619|91.1850|389|35|1_45
Nampula|MZ|-15.1165|39.2666|389|20|1_5
Arlington|US|32.7357|-97.1081|388|162|28_13
Cleveland|US|41.4995|-81.6954|388|163|29_9
Iloilo|PH|10.6969|122.5644|388|55|8_31
Campos dos Goytacazes|BR|-21.7523|-41.3304|387|178|31_43
Resistencia|AR|-27.4606|-58.9839|387|171|30_23
Mişrātah|LY|32.3753|15.0925|386|15|0_27
Mauá|BR|-23.6678|-46.4614|386|178|31_15
Bochum|DE|51.4817|7.2165|386|71|11_9
Sector 3|RO|44.4234|26.1687|385|91|18_2
Toyonaka|JP|34.7824|135.4693|384|43|6_7
Iztacalco|MX|19.3953|-99.0978|384|149|26_26
Betim|BR|-19.9678|-44.1983|384|178|31_47
Fukuyama|JP|34.4833|133.3667|383|43|5_27
Delmas 73|HT|18.5447|-72.3028|383|143|26_12
Batman|TR|37.8874|41.1322|382|130|25_3
Wellington|NZ|-41.2866|174.7756|382|168|30_8
Las Palmas de Gran Canaria|ES|28.0997|-15.4134|382|73|12_8
Mazatlán|MX|23.2329|-106.4062|382|145|26_14
Caxias do Sul|BR|-29.1681|-51.1794|381|178|31_1
Nizhny Tagil|RU|57.9194|59.9650|381|101|20_15
Irapuato|MX|20.6767|-101.3563|381|149|26_35
Bochum-Hordel|DE|51.5017|7.1756|380|71|11_10
Pānihāti|IN|22.6909|88.3740|379|42|5_12
Toyohashi|JP|34.7667|137.3833|378|43|6_6
Laval|CA|45.5699|-73.6920|377|135|25_26
Huancayo|PE|-12.0651|-75.2049|377|189|32_27
Makiyivka|UA|48.0478|37.9258|377|114|22_3
Kahramanmaraş|TR|37.5847|36.9264|376|130|24_31
Minato|JP|34.2152|135.1501|375|43|5_31
Tirana|AL|41.3275|19.8189|375|64|9_24
São José do Rio Preto|BR|-20.8197|-49.3794|375|178|31_29
Kaunas|LT|54.9027|23.9096|375|83|16_6
Nuevo Laredo|MX|27.4763|-99.5164|374|151|27_2
Bakersfield|US|35.3733|-119.0187|374|159|27_22
Seremban|MY|2.7297|101.9381|373|53|8_21
Stoke-on-Trent|GB|53.0042|-2.1854|373|77|14_12
Van|TR|38.4946|43.3832|372|130|25_5
Honolulu|US|21.3069|-157.8583|372|158|27_16
Brno|CZ|49.1952|16.6080|370|70|11_0
Tampa|US|27.9475|-82.4584|369|163|29_3
Sector 6|RO|44.4358|26.0165|368|91|18_4
Nara-shi|JP|34.6850|135.8048|367|43|5_33
Ahmadnagar|IN|19.0946|74.7384|367|42|3_24
Olinda|BR|-8.0089|-34.8553|367|185|32_4
Kenitra|MA|34.2610|-6.5802|367|16|0_35
Bydgoszcz|PL|53.1235|18.0076|366|89|17_5
Kuantan|MY|3.8077|103.3260|366|53|8_27
Bologna|IT|44.4938|11.3387|366|82|15_13
Cheonan|KR|36.8065|127.1522|365|47|7_34
Al Qadarif|SD|14.0349|35.3834|364|25|1_23
Christchurch|NZ|-43.5333|172.6333|364|168|30_7
Stavropol’|RU|45.0428|41.9734|363|94|19_6
Toyota|JP|35.0833|137.1500|362|43|6_13
Manukau City|NZ|-36.9928|174.8799|362|168|30_9
Ataşehir|TR|40.9833|29.1167|362|130|24_22
Carapicuíba|BR|-23.5227|-46.8350|361|178|31_19
Wuppertal|DE|51.2563|7.1482|361|71|11_6
Ulan-Ude|RU|51.8272|107.6063|360|108|21_3
Nagano|JP|36.6500|138.1833|360|43|7_9
Lublin|PL|51.2500|22.5667|360|89|17_7
Aurora|US|39.7294|-104.8319|359|161|28_5
Coventry|GB|52.4066|-1.5122|359|77|14_9
Halifax|CA|44.6464|-63.5729|359|136|25_28
Taraz|KZ|42.9000|71.3667|358|48|8_10
Manizales|CO|5.0689|-75.5174|358|187|32_16
Kwangmyŏng|KR|37.4772|126.8664|358|47|8_4
Zanjān|IR|36.6764|48.4963|357|123|23_18
Iwaki|JP|37.0500|140.8833|357|43|7_11
Bacoor|PH|14.4590|120.9385|357|55|8_35
Asahikawa|JP|43.7706|142.3649|357|43|7_17
Arkhangel’sk|RU|64.5401|40.5433|356|94|19_18
Bilbao|ES|43.2627|-2.9253|355|74|13_7
Santiago del Estero|AR|-27.7951|-64.2615|355|171|30_14
Takatsuki|JP|34.8483|135.6168|354|43|6_9
Barinas|VE|8.6226|-70.2075|353|192|32_39
Neiva|CO|2.9273|-75.2819|353|187|32_11
Okazaki|JP|34.9500|137.1667|352|43|6_10
Bandar Abbas|IR|27.1865|56.2808|352|123|23_23
Vinnytsia|UA|49.2328|28.4810|352|114|21_18
Ras Al Khaimah City|AE|25.7895|55.9432|352|117|22_12
Suita|JP|34.7614|135.5157|352|43|6_5
Anaheim|US|33.8353|-117.9145|351|159|27_20
Muzaffarnagar|IN|29.4709|77.7033|350|42|4_43
Florence|IT|43.7792|11.2463|349|82|15_12
Latur|IN|18.3972|76.5678|349|42|4_15
Campina Grande|BR|-7.2306|-35.8811|349|182|32_5
Etobicoke|CA|43.6542|-79.5671|348|135|25_19
Camagüey|CU|21.3808|-77.9169|348|138|26_2
Chifeng|CN|42.2683|118.9636|347|36|2_57
Nur-Sultan|KZ|51.1801|71.4460|346|48|8_12
Belgorod|RU|50.6107|36.5802|345|94|18_15
Kosti|SD|13.1629|32.6635|345|25|1_21
Doha|QA|25.2855|51.5310|345|127|24_5
Kurgan|RU|55.4500|65.3333|343|101|20_16
Rangpur|BD|25.7466|89.2517|343|35|2_0
Vitebsk|BY|55.1904|30.2049|343|68|10_10
Iligan|PH|8.2289|124.2434|343|55|9_3
Soledad|CO|10.9184|-74.7646|343|187|32_23
Zhongshan|CN|22.5168|113.3852|342|36|2_18
Piracicaba|BR|-22.7253|-47.6492|342|178|31_26
Zürich|CH|47.3667|8.5500|342|69|10_12
Arusha|TZ|-3.3667|36.6833|341|29|1_33
Kōriyama|JP|37.4000|140.3833|341|43|7_12
Plovdiv|BG|42.1500|24.7500|340|67|10_4
Celaya|MX|20.5235|-100.8157|340|149|26_31
Chitungwiza|ZW|-18.0127|31.0755|340|31|1_37
Kashiwa|JP|35.8622|139.9773|340|43|7_2
Latakia|SY|35.5317|35.7901|340|129|24_10
Tokorozawa|JP|35.7992|139.4690|339|43|7_0
Corrientes|AR|-27.4678|-58.8344|339|171|30_22
Kaluga|RU|54.5293|36.2754|339|94|18_20
Macapá|BR|0.0389|-51.0664|339|181|31_6
Cuernavaca|MX|18.9261|-99.2308|339|149|26_19
Nice|FR|43.7031|7.2661|339|76|13_13
Kaesŏng|KP|37.9708|126.5544|338|46|7_20
Kawagoe|JP|35.9086|139.4853|338|43|7_6
Tungi|BD|23.8915|90.4023|338|35|1_47
Krasnogvargeisky|RU|59.9731|30.4761|337|94|18_12
Itaquaquecetuba|BR|-23.4861|-46.3483|337|178|31_21
Simferopol|UA|44.9572|34.1108|336|115|21_21
Kochi|JP|33.5500|133.5333|336|43|5_21
Sunderland|GB|54.9046|-1.3822|335|77|15_2
Santa Ana|US|33.7456|-117.8678|335|159|27_18
Bauru|BR|-22.3147|-49.0606|335|178|31_27
San José|CR|9.9333|-84.0833|335|137|25_29
Alicante|ES|38.3452|-0.4815|335|74|13_2
Takamatsu|JP|34.3333|134.0500|334|43|5_25
Qazvin|IR|36.2688|50.0041|334|123|23_17
Muzaffarpur|IN|26.1226|85.3906|333|42|5_8
Montes Claros|BR|-16.7350|-43.8617|332|178|31_51
Bielefeld|DE|52.0333|8.5333|332|71|11_12
Mathura|IN|27.5035|77.6722|331|42|4_31
Khorramabad|IR|33.4878|48.3558|330|123|23_11
Patiala|IN|30.3362|76.3922|329|42|4_45
Brent|GB|51.5531|-0.3023|329|77|14_8
Córdoba|ES|37.8916|-4.7728|328|74|12_12
Chandrapur|IN|19.9508|79.2952|328|42|4_18
Canoas|BR|-29.9178|-51.1836|328|178|31_0
Sochi|RU|43.5992|39.7257|328|94|19_5
Chongjin|KP|41.7956|129.7758|327|46|7_25
Yanji|CN|42.9075|129.5078|327|36|3_1
Bhilwara|IN|25.3471|74.6408|326|42|3_35
Tétouan|MA|35.5784|-5.3684|326|16|0_36
Mogi das Cruzes|BR|-23.5228|-46.1883|326|178|31_18
Toyama|JP|36.7000|137.2167|326|43|7_10
Piura|PE|-5.1945|-80.6328|325|189|32_32
Thrissur|IN|10.5167|76.2167|325|42|4_4
São Vicente|BR|-23.9631|-46.3919|324|178|31_11
Oryol|RU|52.9651|36.0785|324|94|18_17
Corpus Christi|US|27.8006|-97.3964|324|162|28_7
Posadas|AR|-27.3671|-55.8961|324|171|30_24
Volzhsky|RU|48.7858|44.7797|323|95|19_9
Ixtapaluca|MX|19.3156|-98.8828|322|149|27_5
Jundiaí|BR|-23.1864|-46.8842|322|178|31_23
San Miguelito|PA|9.0503|-79.4707|322|155|27_13
Smolensk|RU|54.7818|32.0401|321|94|18_10
Ciudad del Este|PY|-25.5097|-54.6111|321|190|32_37
Pelotas|BR|-31.7700|-52.3410|321|178|30_29
Kherson|UA|46.6558|32.6178|320|114|21_16
Akita|JP|39.7167|140.1167|320|43|7_15
Thiès|SN|14.7894|-16.9260|320|26|1_28
Anápolis|BR|-16.3267|-48.9528|320|178|31_33
Murmansk|RU|68.9792|33.0925|319|94|19_3
Holguín|CU|20.8872|-76.2631|319|139|26_1
Ust-Kamenogorsk|KZ|49.9714|82.6059|319|48|8_14
Ad Dīwānīyah|IQ|31.9929|44.9255|319|122|23_2
Reading|GB|51.4562|-0.9711|318|77|14_7
Iaşi|RO|47.1667|27.6000|318|91|18_7
Valladolid|ES|41.6552|-4.7237|318|74|12_14
Poltava|UA|49.5937|34.5407|318|114|22_4
Koshigaya|JP|35.8903|139.7892|317|43|7_4
Vladikavkaz|RU|43.0367|44.6678|317|94|19_4
Hrodna|BY|53.6884|23.8258|317|68|10_7
Katowice|PL|50.2584|19.0275|317|89|17_1
Rohtak|IN|28.8945|76.5892|317|42|4_41
Chimbote|PE|-9.0853|-78.5783|317|189|32_29
Cluj-Napoca|RO|46.7667|23.6000|317|91|18_6
Calamba|PH|14.2117|121.1653|317|55|8_32
Cherepovets|RU|59.1333|37.9000|316|94|19_2
St. Louis|US|38.6273|-90.1979|316|162|29_0
Armenia|CO|4.5339|-75.6811|315|187|32_14
Timişoara|RO|45.7537|21.2257|315|91|18_5
Vologda|RU|59.2239|39.8840|315|94|19_17
Kingston upon Hull|GB|53.7446|-0.3352|314|77|14_16
Soacha|CO|4.5794|-74.2168|314|187|32_20
Temara|MA|33.9287|-6.9066|314|16|0_31
Preston|GB|53.7628|-2.7045|313|77|15_0
Denizli|TR|37.7742|29.0875|313|130|24_14
Ikeja|NG|6.5965|3.3420|313|23|1_10
Bonn|DE|50.7344|7.0955|313|71|11_3
Ostrava|CZ|49.8347|18.2820|313|70|11_1
Varna|BG|43.2167|27.9167|313|67|10_6
Vitória|BR|-20.3194|-40.3378|313|178|31_45
Cusco|PE|-13.5226|-71.9673|312|189|32_34
Maringá|BR|-23.4253|-51.9386|312|178|31_2
Miyazaki|JP|31.9167|131.4167|311|43|5_17
Guarujá|BR|-23.9931|-46.2564|310|178|31_10
Sariwŏn|KP|38.5072|125.7558|310|46|7_21
Vladimir|RU|56.1365|40.3966|310|94|19_13
Chita|RU|52.0317|113.5009|308|109|21_4
Porto Velho|BR|-8.7619|-63.9039|306|176|30_27
Franca|BR|-20.5386|-47.4008|305|178|31_30
Saransk|RU|54.1838|45.1749|303|94|20_3
Malmö|SE|55.6059|13.0007|302|111|21_8
Surgut|RU|61.2500|73.4167|300|101|20_19
Yangshuo|CN|24.7808|110.4897|300|36|2_8
Catania|IT|37.4922|15.0704|291|82|16_3
Victoria|CA|48.4359|-123.3516|290|132|25_11
Bari|IT|41.1207|16.8698|277|82|16_4
Nantes|FR|47.2172|-1.5534|277|76|13_11
Strasbourg|FR|48.5839|7.7455|275|76|14_1
Ljubljana|SI|46.0511|14.5051|272|112|21_11
Windhoek|NA|-22.5594|17.0832|268|21|1_6
Haifa|IL|32.8184|34.9885|267|121|23_0
Porto|PT|41.1496|-8.6110|250|90|18_1
Granada|ES|37.1882|-3.6067|234|74|12_10
Bordeaux|FR|44.8404|-0.5805|232|76|13_10
Gent|BE|51.0500|3.7167|231|66|10_2
Lille|FR|50.6330|3.0586|228|76|14_2
Ashdod|IL|31.7921|34.6497|225|121|22_24
Rishon LeZion|IL|31.9710|34.7894|220|121|22_26
Verona|IT|45.4299|10.9844|219|82|16_0
Hobart|AU|-42.8794|147.3294|217|167|30_6
Bergen|NO|60.3930|5.3242|214|88|16_13
Cartagena|ES|37.6051|-0.9862|212|74|13_0
Chiang Mai|TH|18.7904|98.9847|201|58|9_9
Nicosia|CY|35.1753|33.3642|200|119|22_14
Petah Tikva|IL|32.0871|34.8875|200|121|22_31
Vientiane|LA|17.9667|102.6000|197|49|8_15
Salt Lake City|US|40.7608|-111.8911|193|161|27_33
Trieste|IT|45.6495|13.7768|187|82|16_2
Netanya|IL|32.3329|34.8599|172|121|22_32
Holon|IL|32.0103|34.7792|166|121|22_27
Basel|CH|47.5584|7.5733|164|69|10_13
Bnei Brak|IL|32.0807|34.8338|154|121|22_29
Limassol|CY|34.6841|33.0379|154|118|22_13
Pasadena|US|29.6911|-95.2091|154|162|28_9
Salzburg|AT|47.7994|13.0440|153|65|9_26
Savannah|US|32.0835|-81.0998|146|163|29_5
Pasadena|US|34.1478|-118.1445|142|159|27_21
Rehovot|IL|31.8942|34.8120|133|121|22_25
Charleston|US|32.7766|-79.9309|133|163|29_12
Innsbruck|AT|47.2627|11.3945|132|65|9_25
Bat Yam|IL|32.0238|34.7518|129|121|22_28
Ramat Gan|IL|32.0823|34.8107|128|121|22_30
Batumi|GE|41.6423|41.6339|122|37|3_5
Bern|CH|46.9481|7.4474|122|69|10_11
Reykjavík|IS|64.1355|-21.8954|119|81|15_6
Boulder|US|40.0150|-105.2706|107|161|28_3
Ashkelon|IL|31.6693|34.5715|106|121|22_21
Beit Shemesh|IL|31.7307|34.9929|67|121|22_22
Kiryat Motzkin|IL|32.8371|35.0776|39|121|23_1
Nesher|IL|32.7662|35.0442|21|121|22_33`;
// an extra city gets a number with a half, 1000.5 and up. lists over the 18 main cities don't see it, everything that asks for one city does
const XCITY=XC.split('\n').map((l,k)=>{const[n,c,la,lo,p,z,key]=l.split('|'),i=1000.5+k,a=[n,XCC[c],+la,+lo,Math.max(6,Math.min(80,Math.round(Math.sqrt(+p)*.9))),XTZ[+z],XRG[c],+la,+lo];a.key='x'+key;a.x=1;a.cc=c;a.pop=+p*1000;CITY[i]=a;return i}),isX=i=>i>=1000;
