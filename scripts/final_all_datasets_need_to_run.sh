#!/usr/bin/env bash

open_source_not_selected=(
    black_78 black_200 black_298 black_3 black_137 black_172 black_48 black_253 black_260 black_148 black_216 black_92
    black_191 black_29 black_70 black_162 black_278 black_140 black_24 black_217 black_232 black_50 black_23 black_289
    black_210 black_161 black_165 black_218 black_309 black_54 black_13 black_157 black_57 black_175 black_26 black_303
    black_89 black_96 black_181 black_21 black_75 black_43 black_270 black_73 black_42 black_268 black_132 black_292
    black_147 black_146 black_277 black_30 black_276 black_211 black_25 black_196 black_214 black_61 black_167 black_93
    black_145 black_233 black_142 black_32 black_154 black_37 black_126 black_192 black_284 black_130 black_0 black_12
    black_258 black_166 black_127 black_65 black_199 black_2 black_110 black_69 black_252 black_81 black_205 black_158
    black_269 black_215 black_139 black_20 black_155 black_159 black_34 black_144 black_82 black_280 black_315 black_202
    black_18 black_36 black_224 black_102 black_152 black_227 black_4 black_180 black_267 black_283 black_123 black_91
    black_185 black_308 black_234 black_56 black_220 black_156 black_68 black_105 black_222 black_197 black_95 black_98
    black_231 black_27 black_113 black_190 black_247 black_265 black_263 black_248 black_151 black_230 black_281 black_135
    black_206 black_178 black_204 black_274 black_49 black_295 black_225 black_264 black_305 black_195 black_257 black_160
    black_133 black_72 black_143 black_67 black_14 black_254 black_108 black_256 black_88 black_138 black_77 black_141
    black_10 black_226 black_58 black_177 black_94 black_64 black_312 black_279 black_238 black_259 black_39 black_186
    black_255 black_282 black_310 black_163 black_47 black_131 black_128 black_112 black_41 black_87 black_176 black_83
    black_307 black_60 black_293 black_136 black_149 black_184 black_239 black_55 black_219 black_8 black_240 black_174
    black_301 black_249 black_115 black_6 black_90 black_221 black_246 flask_380 flask_83 flask_31 flask_338 flask_319
    flask_184 flask_44 flask_172 flask_350 flask_68 flask_340 flask_336 flask_17 flask_90 flask_67 flask_384 flask_162
    flask_37 flask_84 flask_128 flask_333 flask_252 flask_275 flask_289 flask_45 flask_307 flask_94 flask_29 flask_201
    flask_277 flask_39 flask_197 flask_213 flask_337 flask_335 flask_130 flask_361 flask_328 flask_186 flask_121 flask_137
    flask_210 flask_290 flask_53 flask_108 flask_106 flask_20 flask_298 flask_72 flask_180 flask_378 flask_151 flask_78
    flask_353 flask_14 flask_329 flask_101 flask_0 flask_262 flask_85 flask_21 flask_131 flask_322 flask_26 flask_109
    flask_141 flask_224 flask_25 flask_323 flask_185 flask_300 flask_167 flask_178 flask_62 flask_132 flask_157 flask_243
    flask_270 flask_295 flask_113 flask_56 flask_237 flask_390 flask_159 flask_239 flask_286 flask_199 flask_358 flask_143
    flask_163 flask_253 flask_247 flask_259 flask_223 flask_341 flask_343 flask_192 flask_325 flask_368 flask_218 flask_236
    flask_87 flask_209 flask_194 flask_306 flask_230 flask_308 flask_287 flask_74 flask_342 flask_19 flask_114 flask_327
    flask_293 flask_278 flask_103 flask_50 flask_22 flask_371 flask_281 flask_235 flask_279 flask_206 flask_24 flask_80
    flask_389 flask_274 flask_260 flask_205 flask_233 flask_91 flask_324 flask_364 flask_332 flask_66 flask_267 flask_182
    flask_362 flask_195 flask_234 flask_123 flask_88 flask_169 flask_111 flask_334 flask_318 flask_16 flask_11 flask_347
    flask_283 flask_116 flask_320 flask_179 flask_268 flask_77 flask_175 flask_73 flask_217 flask_134 flask_304 flask_23
    flask_177 flask_98 flask_345 flask_70 flask_75 flask_383 flask_97 flask_248 flask_222 flask_38 flask_299 flask_1
    flask_174 flask_221 flask_122 flask_3 flask_193 flask_254 flask_133 flask_198 flask_225 flask_352 flask_377 flask_135
    flask_54 flask_86 flask_357 flask_367 flask_150 flask_49 flask_242 flask_13 flask_32 flask_241 flask_386 flask_126
    flask_316 flask_35 flask_266 pandas_4616 pandas_15356 pandas_5078 pandas_895 pandas_4932 pandas_19271 pandas_24471 pandas_22357 pandas_9328
    pandas_6738 pandas_3868 pandas_23846 pandas_10553 pandas_3028 pandas_22854 pandas_7325 pandas_1194 pandas_24767 pandas_12568 pandas_7973 pandas_5547
    pandas_11546 pandas_17341 pandas_10766 pandas_5702 pandas_2324 pandas_8072 pandas_13089 pandas_18535 pandas_9082 pandas_12482 pandas_11150 pandas_4450
    pandas_15936 pandas_21858 pandas_2100 pandas_23460 pandas_15088 pandas_21006 pandas_3195 pandas_13540 pandas_338 pandas_2638 pandas_3911 pandas_4901
    pandas_8463 pandas_3270 pandas_9803 pandas_5781 pandas_11207 pandas_7150 pandas_60 pandas_11748 pandas_4873 pandas_25604 pandas_12501 pandas_22270
    pandas_4528 pandas_11260 pandas_20138 pandas_14121 pandas_2275 pandas_24995 pandas_1492 pandas_22722 pandas_11606 pandas_319 pandas_3703 pandas_9104
    pandas_9785 pandas_8872 pandas_2541 pandas_23536 pandas_17872 pandas_11581 pandas_5960 pandas_22167 pandas_3599 pandas_4088 pandas_20476 pandas_25115
    pandas_14681 pandas_3652 pandas_1068 pandas_83 pandas_7572 pandas_10008 pandas_6523 pandas_669 pandas_13150 pandas_18571 pandas_23255 pandas_25359
    pandas_15028 pandas_19304 pandas_19780 pandas_18558 pandas_5000 pandas_14029 pandas_24867 pandas_12903 pandas_20989 pandas_19788 pandas_13563 pandas_18416
    pandas_12970 pandas_1008 pandas_18149 pandas_24418 pandas_14874 pandas_5403 pandas_8741 pandas_8041 pandas_12461 pandas_830 pandas_5081 pandas_18266
    pandas_23755 pandas_9898 pandas_14026 pandas_22147 pandas_430 pandas_6901 pandas_15710 pandas_22822 pandas_14340 pandas_13692 pandas_18958 pandas_2174
    pandas_21516 pandas_25320 pandas_11714 pandas_18195 pandas_23644 pandas_3089 pandas_16320 pandas_11498 pandas_4300 pandas_541 pandas_10442 pandas_14632
    pandas_18744 pandas_21422 pandas_12108 pandas_7869 pandas_13762 pandas_7582 pandas_10659 pandas_10235 pandas_16753 pandas_23875 pandas_21182 pandas_24401
    pandas_17904 pandas_20741 pandas_18429 pandas_1124 pandas_22025 pandas_15362 pandas_13705 pandas_4886 pandas_15392 pandas_14293 pandas_25587 pandas_18505
    pandas_15335 pandas_21856 pandas_8414 pandas_24798 pandas_4480 pandas_5695 pandas_19455 pandas_13514 pandas_23645 pandas_21416 pandas_21095 pandas_18071
    pandas_14512 pandas_9989 pandas_3985 pandas_8893 pandas_4837 pandas_7780 pandas_2442 pandas_21819 pandas_4885 pandas_6112 pandas_18200 pandas_19807
    pandas_11962 pandas_5746 pandas_22622 pandas_17362 pandas_24059 pandas_22716 pandas_1055 pandas_24301 pandas_7951 pandas_22215 scrapy_462 scrapy_1110
    scrapy_1286 scrapy_235 scrapy_428 scrapy_605 scrapy_92 scrapy_147 scrapy_583 scrapy_1108 scrapy_443 scrapy_525 scrapy_1121 scrapy_507
    scrapy_914 scrapy_974 scrapy_1009 scrapy_1485 scrapy_468 scrapy_724 scrapy_712 scrapy_893 scrapy_834 scrapy_1250 scrapy_1232 scrapy_542
    scrapy_573 scrapy_666 scrapy_339 scrapy_982 scrapy_1219 scrapy_315 scrapy_1489 scrapy_1321 scrapy_897 scrapy_463 scrapy_943 scrapy_63
    scrapy_862 scrapy_1333 scrapy_856 scrapy_164 scrapy_320 scrapy_321 scrapy_1356 scrapy_481 scrapy_1401 scrapy_638 scrapy_734 scrapy_471
    scrapy_599 scrapy_1312 scrapy_650 scrapy_910 scrapy_1106 scrapy_606 scrapy_323 scrapy_1306 scrapy_1420 scrapy_593 scrapy_1085 scrapy_314
    scrapy_883 scrapy_202 scrapy_15 scrapy_192 scrapy_1472 scrapy_1319 scrapy_1012 scrapy_1199 scrapy_959 scrapy_1187 scrapy_127 scrapy_459
    scrapy_173 scrapy_1198 scrapy_1285 scrapy_157 scrapy_35 scrapy_405 scrapy_166 scrapy_1166 scrapy_1191 scrapy_527 scrapy_1324 scrapy_1274
    scrapy_502 scrapy_1223 scrapy_552 scrapy_1209 scrapy_710 scrapy_964 scrapy_397 scrapy_480 scrapy_1344 scrapy_318 scrapy_343 scrapy_755
    scrapy_48 scrapy_995 scrapy_1102 scrapy_1203 scrapy_17 scrapy_1412 scrapy_1160 scrapy_10 scrapy_1376 scrapy_738 scrapy_1398 scrapy_445
    scrapy_798 scrapy_438 scrapy_1504 scrapy_211 scrapy_693 scrapy_859 scrapy_213 scrapy_1017 scrapy_905 scrapy_1416 scrapy_1143 scrapy_1334
    scrapy_285 scrapy_1137 scrapy_1125 scrapy_91 scrapy_1346 scrapy_1118 scrapy_739 scrapy_308 scrapy_1357 scrapy_294 scrapy_1027 scrapy_532
    scrapy_795 scrapy_887 scrapy_1477 scrapy_803 scrapy_800 scrapy_297 scrapy_222 scrapy_0 scrapy_40 scrapy_904 scrapy_997 scrapy_76
    scrapy_466 scrapy_761 scrapy_4 scrapy_620 scrapy_483 scrapy_537 scrapy_1185 scrapy_167 scrapy_1278 scrapy_819 scrapy_1063 scrapy_667
    scrapy_41 scrapy_767 scrapy_1338 scrapy_24 scrapy_403 scrapy_541 scrapy_429 scrapy_130 scrapy_1004 scrapy_567 scrapy_1060 scrapy_589
    scrapy_456 scrapy_1455 scrapy_791 scrapy_286 scrapy_1432 scrapy_1403 scrapy_662 scrapy_1243 scrapy_805 scrapy_247 scrapy_614 scrapy_1006
    scrapy_1100 scrapy_232 scrapy_18 scrapy_1317 scrapy_1460 scrapy_895 scrapy_1237 scrapy_735 scrapy_26 scrapy_940 scrapy_30 scrapy_1484
    scrapy_269 scrapy_534 scrapy_1016 scrapy_822 scrapy_829 tensorflow_14753 tensorflow_43820 tensorflow_42687 tensorflow_1130 tensorflow_30273 tensorflow_43629 tensorflow_37202
    tensorflow_25116 tensorflow_7 tensorflow_54887 tensorflow_30692 tensorflow_17553 tensorflow_47380 tensorflow_57971 tensorflow_2048 tensorflow_9033 tensorflow_3109 tensorflow_43512 tensorflow_25834
    tensorflow_17364 tensorflow_33884 tensorflow_55728 tensorflow_13141 tensorflow_6155 tensorflow_33643 tensorflow_56587 tensorflow_13649 tensorflow_55491 tensorflow_44502 tensorflow_27619 tensorflow_30112
    tensorflow_35270 tensorflow_3910 tensorflow_49741 tensorflow_48503 tensorflow_45155 tensorflow_9506 tensorflow_15266 tensorflow_10174 tensorflow_52786 tensorflow_19128 tensorflow_43864 tensorflow_56268
    tensorflow_9864 tensorflow_9510 tensorflow_35583 tensorflow_15908 tensorflow_26814 tensorflow_32575 tensorflow_36524 tensorflow_44431 tensorflow_36776 tensorflow_51999 tensorflow_55549 tensorflow_27961
    tensorflow_21567 tensorflow_56819 tensorflow_55959 tensorflow_8447 tensorflow_20878 tensorflow_35512 tensorflow_7414 tensorflow_45985 tensorflow_4672 tensorflow_39360 tensorflow_6895 tensorflow_58170
    tensorflow_11094 tensorflow_31058 tensorflow_21104 tensorflow_6586 tensorflow_44339 tensorflow_43900 tensorflow_25482 tensorflow_32442 tensorflow_10499 tensorflow_17408 tensorflow_16418 tensorflow_24575
    tensorflow_56660 tensorflow_32411 tensorflow_55092 tensorflow_16089 tensorflow_15379 tensorflow_42494 tensorflow_8692 tensorflow_27522 tensorflow_2797 tensorflow_43364 tensorflow_29400 tensorflow_25556
    tensorflow_28822 tensorflow_9386 tensorflow_54096 tensorflow_33744 tensorflow_40391 tensorflow_53750 tensorflow_24411 tensorflow_18675 tensorflow_9133 tensorflow_38173 tensorflow_28992 tensorflow_57335
    tensorflow_58089 tensorflow_39738 tensorflow_307 tensorflow_16308 tensorflow_41174 tensorflow_50886 tensorflow_17177 tensorflow_41171 tensorflow_8980 tensorflow_18341 tensorflow_31998 tensorflow_13216
    tensorflow_7033 tensorflow_38888 tensorflow_11161 tensorflow_12277 tensorflow_47025 tensorflow_46300 tensorflow_15726 tensorflow_15174 tensorflow_25298 tensorflow_14432 tensorflow_19939 tensorflow_5400
    tensorflow_40264 tensorflow_57783 tensorflow_53765 tensorflow_15208 tensorflow_18481 tensorflow_45690 tensorflow_17 tensorflow_13607 tensorflow_429 tensorflow_51713 tensorflow_46222 tensorflow_20684
    tensorflow_42290 tensorflow_12285 tensorflow_18718 tensorflow_37571 tensorflow_46719 tensorflow_52133 tensorflow_39381 tensorflow_56017 tensorflow_38017 tensorflow_17241 tensorflow_7860 tensorflow_54642
    tensorflow_34487 tensorflow_12025 tensorflow_25118 tensorflow_28216 tensorflow_52165 tensorflow_43631 tensorflow_12674 tensorflow_28907 tensorflow_23575 tensorflow_26510 tensorflow_17103 tensorflow_35746
    tensorflow_317 tensorflow_58023 tensorflow_34756 tensorflow_27020 tensorflow_42304 tensorflow_24039 tensorflow_57105 tensorflow_14160 tensorflow_38277 tensorflow_52406 tensorflow_25860 tensorflow_1037
    tensorflow_54613 tensorflow_9572 tensorflow_41176 tensorflow_32253 tensorflow_50419 tensorflow_28464 tensorflow_28152 tensorflow_40992 tensorflow_39307 tensorflow_6262 tensorflow_15037 tensorflow_54201
    tensorflow_7179 tensorflow_1493 tensorflow_16975 tensorflow_10601 tensorflow_1489 tensorflow_43832 tensorflow_53285 tensorflow_40440 tensorflow_17672 tensorflow_2178 tensorflow_32091 tensorflow_17480
    tensorflow_19361
)

open_source_selected=(
    black_79 pandas_23350 scrapy_237
)

so_not_selected=(
    None_402 None_435 None_383 None_201 None_239 None_318 None_797 None_257 None_434 None_234 None_468
    None_601 None_478 None_738 None_351 None_606 None_807 None_657 None_388 None_609 None_159 None_587 None_730
    None_775 None_700 None_530 None_443 None_695 None_758 None_761 None_276 None_243 None_641 None_660 None_485
    None_193 None_762 None_287 None_703 None_421 None_261 None_516 None_538 None_269 None_768 None_244 None_602
    None_197 None_640 None_322 None_296 None_354 None_756 None_590 None_736 None_759 None_710 None_639 None_743
    None_419 None_679 None_580 None_395 None_321 None_681 None_189 None_647 None_169 None_669 None_380 None_213
    None_298 None_628 None_368 None_801 None_632 None_326 None_653 None_251 None_177 None_268 None_191 None_231
    None_684 None_205 None_665 None_346 None_806 None_481 None_356 None_536 None_258 None_350 None_812 None_744
    None_187 None_360 None_620 None_638 None_582 None_614 None_636 None_718 None_589 None_501 None_716 None_786
    None_727 None_407 None_463 None_428 None_490 None_364 None_722 None_646 None_698 None_687 None_331 None_615
    None_491 None_167 None_627 None_202 None_643 None_335 None_571 None_301 None_652 None_792 None_713 None_788
    None_798 None_305 None_340 None_507 None_701 None_666 None_444 None_574 None_427 None_466 None_363 None_409
    None_299 None_158 None_772 None_291 None_624 None_209 None_494 None_194 None_508 None_623 None_549 None_645
    None_333 None_454 None_224 None_548 None_793 None_160 None_495 None_403 None_575 None_355 None_667 None_566
    None_790 None_405 None_151 None_157 None_706 None_220 None_437 None_237 None_248 None_532 None_389 None_642
    None_748 None_324 None_286 None_400 None_387 None_499 None_770 None_579 None_764 None_233 None_462 None_763
    None_586 None_211 None_752 None_332 None_785 None_353 None_779 None_281 None_204 None_447 None_621 None_593
    None_618 None_708 None_682 None_512 None_446 None_417 None_295 None_568 None_415 None_392 None_359 None_561
    None_749 None_745 None_445 None_554 None_503 None_804 None_379 None_555 None_186 None_535 None_376 None_210
    None_735 None_690 None_688 None_451 None_692 None_583 None_339 None_229 None_581 None_344 None_426 None_206
    None_629 None_725 None_271 None_313 None_420 None_182 None_740 None_190 None_254 None_607 None_338 None_650
    None_471 None_789 None_750 None_267 None_813 None_362 None_249 None_569 None_372 None_585 None_341 None_821
    None_563 None_613 None_819 None_196 None_404 None_731 None_676 None_274 None_551 None_457 None_450 None_541
    None_413 None_378 None_674 None_685 None_241 None_175 None_398 None_817 None_634 None_780 None_482 None_662
    None_550 None_279 None_492 None_808 None_458 None_155 None_165 None_518 None_712 None_479 None_391 None_429
    None_694 None_576 None_515 None_612 None_723 None_227 None_369 None_523 None_514 None_757 None_166 None_559
    None_375 None_533 None_520 None_505 None_467 None_673 None_181 None_225 None_823 None_217 None_711 None_704
    None_370 None_195 None_228 None_309 None_573 None_610 None_504 None_328 None_317 None_230 None_431 None_382
    None_784 None_316 None_671 None_668 None_453 None_381 None_746 None_185 None_416 None_678 None_796 None_406
    None_264 None_565 None_774 None_303 None_307 None_292 None_522 None_521 None_777 None_465 None_714 None_48
    None_36 None_25 None_45 None_23 None_38 None_32 None_30 None_46 None_11 None_12 None_33 None_24
    None_15 None_7 None_47 None_14 None_3 None_5 None_9 None_17 None_20 None_39 None_6 None_71
    None_131 None_70 None_113 None_130 None_115 None_88 None_118 None_116 None_133 None_149 None_60 None_146
    None_150 None_81 None_62 None_123 None_127 None_138 None_120 None_121 None_90 None_107 None_85 None_142
    None_109 None_124 None_125 None_65 None_68 None_75 None_129 None_98 None_100 None_74 None_117 None_94
    None_52 None_102 None_80 None_108 None_92 None_54 None_147 None_141 None_79 None_134 None_114 None_119
    None_136 None_99 None_145 None_66 None_140 None_126 None_76 None_110 None_64 None_95 None_105
)

so_selected=(
    None_161 None_168 None_226 None_235 None_263 None_265 None_308 None_342 None_343 None_414 None_425 None_452
    None_493 None_513 None_625 None_659 None_670 None_721 None_815
    None_577
)

open_source_all=(
    "${open_source_not_selected[@]}"
    "${open_source_selected[@]}"
)

so_all=(
    "${so_not_selected[@]}"
    "${so_selected[@]}"
)
