<?php declare(strict_types=1);
// Only approved presentation-only source files and invented scalar input.
$root=$argv[1];
foreach(["app/templates/product-measurements.php","app/modules/Account/Presentation/AccountCenterLabels.php","app/modules/Account/Presentation/AccountIcons.php"] as $f)require $root."/".$f;
$dictionary=require $root."/app/modules/search-engine/i18n/PortalSearchLabels.php";
$cases=[
 "measure_length_it"=>df_product_measurement("length","1 inch","it")==="2,54 cm",
 "measure_weight"=>df_product_measurement("weight","1 kg","en")==="1 kg",
 "measure_unknown"=>df_product_measurement("unknown","1 kg","it")==="1 kg",
 "measure_ambiguous"=>df_product_measurement("width","1,234 inches","it")==="1,234 inches",
 "labels_seven"=>count(array_filter(array_map(fn($l)=>df_account_center_labels($l),["it","en","de","fr","es","nl","pl"])))===7,
 "labels_fallback"=>df_account_center_labels("unsupported")===df_account_center_labels("it"),
 "icons_lookup"=>isset(df_account_icons()["trash-2"])&&df_account_icon("trash-2")===df_account_icons()["trash-2"],
 "icons_unknown"=>df_account_icon("invalid")==="",
 "search_dictionary"=>is_array($dictionary)&&is_string($dictionary["it"]["priceUpdated"]??null)&&is_string($dictionary["en"]["priceUpdated"]??null)
];
foreach($cases as $name=>$ok)echo ($ok?'PASS ':'FAIL '),$name,PHP_EOL;
if(in_array(false,$cases,true))exit(1);
