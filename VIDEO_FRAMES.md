# Selected video frames

[Multicam](#multicam) | [Le2i](#le2i) | [Reconstruction instructions](README.md#reconstruct-the-images)

Each row lists the frames selected from one source file. `a..b` includes both endpoints, `;` separates intervals, and `a..b:10` takes every tenth frame starting at `a`. The fall column uses **filename numbers**. A dash means that all selected frames in the row are non-fall. The decoder always counts from zero.

## Multicam

Filename numbers equal decoder indices.

### Multicam training (168 files, 16,941 frames)

| Source AVI | Filename numbers | Decoder indices | Fall frames | Count |
|---|---|---|---|---:|
| `dataset/chute01/cam1.avi` | 1052..1144 | 1052..1144 | 1083..1113 | 93 |
| `dataset/chute01/cam2.avi` | 1052..1144 | 1052..1144 | 1083..1113 | 93 |
| `dataset/chute01/cam3.avi` | 1057..1149 | 1057..1149 | 1088..1118 | 93 |
| `dataset/chute01/cam4.avi` | 1053..1145 | 1053..1145 | 1084..1114 | 93 |
| `dataset/chute01/cam5.avi` | 1072..1164 | 1072..1164 | 1103..1133 | 93 |
| `dataset/chute01/cam6.avi` | 1055..1147 | 1055..1147 | 1086..1116 | 93 |
| `dataset/chute01/cam7.avi` | 1055..1147 | 1055..1147 | 1086..1116 | 93 |
| `dataset/chute02/cam1.avi` | 369..460 | 369..460 | 400..430 | 92 |
| `dataset/chute02/cam2.avi` | 384..475 | 384..475 | 415..445 | 92 |
| `dataset/chute02/cam3.avi` | 344..435 | 344..435 | 375..405 | 92 |
| `dataset/chute02/cam4.avi` | 360..451 | 360..451 | 391..421 | 92 |
| `dataset/chute02/cam5.avi` | 362..453 | 362..453 | 393..423 | 92 |
| `dataset/chute02/cam6.avi` | 377..468 | 377..468 | 408..438 | 92 |
| `dataset/chute02/cam7.avi` | 377..468 | 377..468 | 408..438 | 92 |
| `dataset/chute03/cam1.avi` | 572..633 | 572..633 | 603..633 | 62 |
| `dataset/chute03/cam2.avi` | 576..637 | 576..637 | 607..637 | 62 |
| `dataset/chute03/cam3.avi` | 568..629 | 568..629 | 599..629 | 62 |
| `dataset/chute03/cam4.avi` | 576..637 | 576..637 | 607..637 | 62 |
| `dataset/chute03/cam5.avi` | 595..656 | 595..656 | 626..656 | 62 |
| `dataset/chute03/cam6.avi` | 580..641 | 580..641 | 611..641 | 62 |
| `dataset/chute03/cam7.avi` | 580..641 | 580..641 | 611..641 | 62 |
| `dataset/chute04/cam1.avi` | 329..421;676..737 | 329..421;676..737 | 360..390;676..706 | 155 |
| `dataset/chute04/cam2.avi` | 336..428;683..744 | 336..428;683..744 | 367..397;683..713 | 155 |
| `dataset/chute04/cam3.avi` | 335..427;682..743 | 335..427;682..743 | 366..396;682..712 | 155 |
| `dataset/chute04/cam4.avi` | 257..349;604..665 | 257..349;604..665 | 288..318;604..634 | 155 |
| `dataset/chute04/cam5.avi` | 325..417;672..733 | 325..417;672..733 | 356..386;672..702 | 155 |
| `dataset/chute04/cam6.avi` | 339..431;686..747 | 339..431;686..747 | 370..400;686..716 | 155 |
| `dataset/chute04/cam7.avi` | 340..432;687..748 | 340..432;687..748 | 371..401;687..717 | 155 |
| `dataset/chute05/cam1.avi` | 326..387 | 326..387 | 326..356 | 62 |
| `dataset/chute05/cam2.avi` | 333..394 | 333..394 | 333..363 | 62 |
| `dataset/chute05/cam3.avi` | 314..375 | 314..375 | 314..344 | 62 |
| `dataset/chute05/cam4.avi` | 320..381 | 320..381 | 320..350 | 62 |
| `dataset/chute05/cam5.avi` | 327..388 | 327..388 | 327..357 | 62 |
| `dataset/chute05/cam6.avi` | 335..396 | 335..396 | 335..365 | 62 |
| `dataset/chute05/cam7.avi` | 337..398 | 337..398 | 337..367 | 62 |
| `dataset/chute06/cam1.avi` | 532..562;583..633;640..670 | 532..562;583..633;640..670 | 583..633 | 113 |
| `dataset/chute06/cam2.avi` | 632..662;683..733;740..770 | 632..662;683..733;740..770 | 683..733 | 113 |
| `dataset/chute06/cam3.avi` | 638..668;689..739;746..776 | 638..668;689..739;746..776 | 689..739 | 113 |
| `dataset/chute06/cam4.avi` | 622..652;673..723;730..760 | 622..652;673..723;730..760 | 673..723 | 113 |
| `dataset/chute06/cam5.avi` | 622..652;673..723;730..760 | 622..652;673..723;730..760 | 673..723 | 113 |
| `dataset/chute06/cam6.avi` | 635..665;686..736;743..773 | 635..665;686..736;743..773 | 686..736 | 113 |
| `dataset/chute06/cam7.avi` | 635..665;686..736;743..773 | 635..665;686..736;743..773 | 686..736 | 113 |
| `dataset/chute07/cam1.avi` | 473..534 | 473..534 | 504..534 | 62 |
| `dataset/chute07/cam2.avi` | 460..521 | 460..521 | 491..521 | 62 |
| `dataset/chute07/cam3.avi` | 460..521 | 460..521 | 491..521 | 62 |
| `dataset/chute07/cam4.avi` | 445..506 | 445..506 | 476..506 | 62 |
| `dataset/chute07/cam5.avi` | 463..524 | 463..524 | 494..524 | 62 |
| `dataset/chute07/cam6.avi` | 463..524 | 463..524 | 494..524 | 62 |
| `dataset/chute07/cam7.avi` | 463..524 | 463..524 | 494..524 | 62 |
| `dataset/chute08/cam1.avi` | 332..393 | 332..393 | 363..393 | 62 |
| `dataset/chute08/cam2.avi` | 319..380 | 319..380 | 350..380 | 62 |
| `dataset/chute08/cam3.avi` | 240..301 | 240..301 | 271..301 | 62 |
| `dataset/chute08/cam4.avi` | 321..382 | 321..382 | 352..382 | 62 |
| `dataset/chute08/cam5.avi` | 304..365 | 304..365 | 335..365 | 62 |
| `dataset/chute08/cam6.avi` | 321..382 | 321..382 | 352..382 | 62 |
| `dataset/chute08/cam7.avi` | 321..382 | 321..382 | 352..382 | 62 |
| `dataset/chute09/cam1.avi` | 612..704 | 612..704 | 643..673 | 93 |
| `dataset/chute09/cam2.avi` | 603..695 | 603..695 | 634..664 | 93 |
| `dataset/chute09/cam3.avi` | 594..686 | 594..686 | 625..655 | 93 |
| `dataset/chute09/cam4.avi` | 612..704 | 612..704 | 643..673 | 93 |
| `dataset/chute09/cam5.avi` | 606..698 | 606..698 | 637..667 | 93 |
| `dataset/chute09/cam6.avi` | 606..698 | 606..698 | 637..667 | 93 |
| `dataset/chute09/cam7.avi` | 606..698 | 606..698 | 637..667 | 93 |
| `dataset/chute10/cam1.avi` | 499..581 | 499..581 | 530..550 | 83 |
| `dataset/chute10/cam2.avi` | 499..581 | 499..581 | 530..550 | 83 |
| `dataset/chute10/cam3.avi` | 504..586 | 504..586 | 535..555 | 83 |
| `dataset/chute10/cam4.avi` | 518..600 | 518..600 | 549..569 | 83 |
| `dataset/chute10/cam5.avi` | 497..579 | 497..579 | 528..548 | 83 |
| `dataset/chute10/cam6.avi` | 502..584 | 502..584 | 533..553 | 83 |
| `dataset/chute10/cam7.avi` | 504..586 | 504..586 | 535..555 | 83 |
| `dataset/chute11/cam1.avi` | 454..546 | 454..546 | 485..515 | 93 |
| `dataset/chute11/cam2.avi` | 435..527 | 435..527 | 466..496 | 93 |
| `dataset/chute11/cam3.avi` | 451..543 | 451..543 | 482..512 | 93 |
| `dataset/chute11/cam4.avi` | 445..537 | 445..537 | 476..506 | 93 |
| `dataset/chute11/cam5.avi` | 431..523 | 431..523 | 462..492 | 93 |
| `dataset/chute11/cam6.avi` | 437..529 | 437..529 | 468..498 | 93 |
| `dataset/chute11/cam7.avi` | 437..529 | 437..529 | 468..498 | 93 |
| `dataset/chute12/cam1.avi` | 590..679 | 590..679 | 621..679 | 90 |
| `dataset/chute12/cam2.avi` | 575..664 | 575..664 | 606..664 | 90 |
| `dataset/chute12/cam3.avi` | 582..671 | 582..671 | 613..671 | 90 |
| `dataset/chute12/cam4.avi` | 577..666 | 577..666 | 608..666 | 90 |
| `dataset/chute12/cam5.avi` | 569..658 | 569..658 | 600..658 | 90 |
| `dataset/chute12/cam6.avi` | 572..661 | 572..661 | 603..661 | 90 |
| `dataset/chute12/cam7.avi` | 576..665 | 576..665 | 607..665 | 90 |
| `dataset/chute13/cam1.avi` | 703..733;844..874 | 703..733;844..874 | 844..874 | 62 |
| `dataset/chute13/cam2.avi` | 720..750;861..891 | 720..750;861..891 | 861..891 | 62 |
| `dataset/chute13/cam3.avi` | 687..717;828..858 | 687..717;828..858 | 828..858 | 62 |
| `dataset/chute13/cam4.avi` | 694..724;835..865 | 694..724;835..865 | 835..865 | 62 |
| `dataset/chute13/cam5.avi` | 714..744;855..885 | 714..744;855..885 | 855..885 | 62 |
| `dataset/chute13/cam6.avi` | 714..744;855..885 | 714..744;855..885 | 855..885 | 62 |
| `dataset/chute13/cam7.avi` | 723..753;864..894 | 723..753;864..894 | 864..894 | 62 |
| `dataset/chute14/cam1.avi` | 1040..1101 | 1040..1101 | 1040..1070 | 62 |
| `dataset/chute14/cam2.avi` | 1027..1088 | 1027..1088 | 1027..1057 | 62 |
| `dataset/chute14/cam3.avi` | 1029..1090 | 1029..1090 | 1029..1059 | 62 |
| `dataset/chute14/cam4.avi` | 991..1052 | 991..1052 | 991..1021 | 62 |
| `dataset/chute14/cam5.avi` | 1019..1080 | 1019..1080 | 1019..1049 | 62 |
| `dataset/chute14/cam6.avi` | 1019..1080 | 1019..1080 | 1019..1049 | 62 |
| `dataset/chute14/cam7.avi` | 998..1059 | 998..1059 | 998..1028 | 62 |
| `dataset/chute15/cam1.avi` | 739..800 | 739..800 | 770..800 | 62 |
| `dataset/chute15/cam2.avi` | 743..804 | 743..804 | 774..804 | 62 |
| `dataset/chute15/cam3.avi` | 743..804 | 743..804 | 774..804 | 62 |
| `dataset/chute15/cam4.avi` | 739..800 | 739..800 | 770..800 | 62 |
| `dataset/chute15/cam5.avi` | 758..819 | 758..819 | 789..819 | 62 |
| `dataset/chute15/cam6.avi` | 764..825 | 764..825 | 795..825 | 62 |
| `dataset/chute15/cam7.avi` | 747..808 | 747..808 | 778..808 | 62 |
| `dataset/chute16/cam1.avi` | 403..433;841..871;919..949 | 403..433;841..871;919..949 | 919..949 | 93 |
| `dataset/chute16/cam2.avi` | 409..439;847..877;925..955 | 409..439;847..877;925..955 | 925..955 | 93 |
| `dataset/chute16/cam3.avi` | 380..410;818..848;896..926 | 380..410;818..848;896..926 | 896..926 | 93 |
| `dataset/chute16/cam4.avi` | 382..412;820..850;898..928 | 382..412;820..850;898..928 | 898..928 | 93 |
| `dataset/chute16/cam5.avi` | 392..422;830..860;908..938 | 392..422;830..860;908..938 | 908..938 | 93 |
| `dataset/chute16/cam6.avi` | 389..419;827..857;905..935 | 389..419;827..857;905..935 | 905..935 | 93 |
| `dataset/chute16/cam7.avi` | 383..413;821..851;899..929 | 383..413;821..851;899..929 | 899..929 | 93 |
| `dataset/chute17/cam1.avi` | 362..392;756..786 | 362..392;756..786 | 756..786 | 62 |
| `dataset/chute17/cam2.avi` | 367..397;761..791 | 367..397;761..791 | 761..791 | 62 |
| `dataset/chute17/cam3.avi` | 356..386;750..780 | 356..386;750..780 | 750..780 | 62 |
| `dataset/chute17/cam4.avi` | 341..371;735..765 | 341..371;735..765 | 735..765 | 62 |
| `dataset/chute17/cam5.avi` | 351..381;745..775 | 351..381;745..775 | 745..775 | 62 |
| `dataset/chute17/cam6.avi` | 341..371;735..765 | 341..371;735..765 | 735..765 | 62 |
| `dataset/chute17/cam7.avi` | 370..400;764..794 | 370..400;764..794 | 764..794 | 62 |
| `dataset/chute18/cam1.avi` | 629..659;670..700 | 629..659;670..700 | 670..700 | 62 |
| `dataset/chute18/cam2.avi` | 635..665;676..706 | 635..665;676..706 | 676..706 | 62 |
| `dataset/chute18/cam3.avi` | 615..645;656..686 | 615..645;656..686 | 656..686 | 62 |
| `dataset/chute18/cam4.avi` | 530..560;571..601 | 530..560;571..601 | 571..601 | 62 |
| `dataset/chute18/cam5.avi` | 615..645;656..686 | 615..645;656..686 | 656..686 | 62 |
| `dataset/chute18/cam6.avi` | 638..668;679..709 | 638..668;679..709 | 679..709 | 62 |
| `dataset/chute18/cam7.avi` | 638..668;679..709 | 638..668;679..709 | 679..709 | 62 |
| `dataset/chute19/cam1.avi` | 439..469;487..517;519..609 | 439..469;487..517;519..609 | 519..609 | 153 |
| `dataset/chute19/cam2.avi` | 447..477;495..525;527..617 | 447..477;495..525;527..617 | 527..617 | 153 |
| `dataset/chute19/cam3.avi` | 436..466;484..514;516..606 | 436..466;484..514;516..606 | 516..606 | 153 |
| `dataset/chute19/cam4.avi` | 439..469;487..517;519..609 | 439..469;487..517;519..609 | 519..609 | 153 |
| `dataset/chute19/cam5.avi` | 425..455;473..503;505..595 | 425..455;473..503;505..595 | 505..595 | 153 |
| `dataset/chute19/cam6.avi` | 449..479;497..527;529..619 | 449..479;497..527;529..619 | 529..619 | 153 |
| `dataset/chute19/cam7.avi` | 420..450;468..498;500..590 | 420..450;468..498;500..590 | 500..590 | 153 |
| `dataset/chute20/cam1.avi` | 375..405;425..455;570..690 | 375..405;425..455;570..690 | 570..690 | 183 |
| `dataset/chute20/cam2.avi` | 359..389;409..439;554..674 | 359..389;409..439;554..674 | 554..674 | 183 |
| `dataset/chute20/cam3.avi` | 350..380;400..430;545..665 | 350..380;400..430;545..665 | 545..665 | 183 |
| `dataset/chute20/cam4.avi` | 360..390;410..440;555..675 | 360..390;410..440;555..675 | 555..675 | 183 |
| `dataset/chute20/cam5.avi` | 360..390;410..440;555..675 | 360..390;410..440;555..675 | 555..675 | 183 |
| `dataset/chute20/cam6.avi` | 354..384;404..434;549..669 | 354..384;404..434;549..669 | 549..669 | 183 |
| `dataset/chute20/cam7.avi` | 354..384;404..434;549..669 | 354..384;404..434;549..669 | 549..669 | 183 |
| `dataset/chute21/cam1.avi` | 558..588;888..918 | 558..588;888..918 | 888..918 | 62 |
| `dataset/chute21/cam2.avi` | 568..598;898..928 | 568..598;898..928 | 898..928 | 62 |
| `dataset/chute21/cam3.avi` | 560..590;890..920 | 560..590;890..920 | 890..920 | 62 |
| `dataset/chute21/cam4.avi` | 538..568;868..898 | 538..568;868..898 | 868..898 | 62 |
| `dataset/chute21/cam5.avi` | 546..576;876..906 | 546..576;876..906 | 876..906 | 62 |
| `dataset/chute21/cam6.avi` | 570..600;900..930 | 570..600;900..930 | 900..930 | 62 |
| `dataset/chute21/cam7.avi` | 570..600;900..930 | 570..600;900..930 | 900..930 | 62 |
| `dataset/chute22/cam1.avi` | 736..766;772..802 | 736..766;772..802 | 772..802 | 62 |
| `dataset/chute22/cam2.avi` | 782..812;818..848 | 782..812;818..848 | 818..848 | 62 |
| `dataset/chute22/cam3.avi` | 787..817;823..853 | 787..817;823..853 | 823..853 | 62 |
| `dataset/chute22/cam4.avi` | 777..807;813..843 | 777..807;813..843 | 813..843 | 62 |
| `dataset/chute22/cam5.avi` | 789..819;825..855 | 789..819;825..855 | 825..855 | 62 |
| `dataset/chute22/cam6.avi` | 782..812;818..848 | 782..812;818..848 | 818..848 | 62 |
| `dataset/chute22/cam7.avi` | 782..812;818..848 | 782..812;818..848 | 818..848 | 62 |
| `dataset/chute23/cam1.avi` | 694..724;1551..1611;1693..1723;3605..3635;4137..4167 | 694..724;1551..1611;1693..1723;3605..3635;4137..4167 | 1551..1611;3605..3635 | 185 |
| `dataset/chute23/cam2.avi` | 715..745;1572..1632;1714..1744;3626..3656;4158..4188 | 715..745;1572..1632;1714..1744;3626..3656;4158..4188 | 1572..1632;3626..3656 | 185 |
| `dataset/chute23/cam3.avi` | 715..745;1602..1632;1714..1744;3626..3656;4158..4188 | 715..745;1602..1632;1714..1744;3626..3656;4158..4188 | 1602..1632;3626..3656 | 155 |
| `dataset/chute23/cam4.avi` | 708..738;1565..1625;1707..1737;3619..3649;4151..4181 | 708..738;1565..1625;1707..1737;3619..3649;4151..4181 | 1565..1625;3619..3649 | 185 |
| `dataset/chute23/cam5.avi` | 717..747;1574..1634;1716..1746;3628..3658;4160..4190 | 717..747;1574..1634;1716..1746;3628..3658;4160..4190 | 1574..1634;3628..3658 | 185 |
| `dataset/chute23/cam6.avi` | 723..753;1580..1640;1722..1752;3634..3664;4166..4196 | 723..753;1580..1640;1722..1752;3634..3664;4166..4196 | 1580..1640;3634..3664 | 185 |
| `dataset/chute23/cam7.avi` | 713..743;1570..1630;1712..1742;3624..3654;4156..4186 | 713..743;1570..1630;1712..1742;3624..3654;4156..4186 | 1570..1630;3624..3654 | 185 |
| `dataset/chute24/cam1.avi` | 351..3471:10 | 351..3471:10 | — | 313 |
| `dataset/chute24/cam2.avi` | 390..3560:10 | 390..3560:10 | — | 318 |
| `dataset/chute24/cam3.avi` | 346..3526:10 | 346..3526:10 | — | 319 |
| `dataset/chute24/cam4.avi` | 330..3500:10 | 330..3500:10 | — | 318 |
| `dataset/chute24/cam5.avi` | 360..3480:10 | 360..3480:10 | — | 313 |
| `dataset/chute24/cam6.avi` | 361..3531:10 | 361..3531:10 | — | 318 |
| `dataset/chute24/cam7.avi` | 366..3516:10 | 366..3516:10 | — | 316 |

### Multicam evaluation (24 files, 2,416 frames)

| Source AVI | Filename numbers | Decoder indices | Fall frames | Count |
|---|---|---|---|---:|
| `dataset/chute01/cam8.avi` | 1049..1141 | 1049..1141 | 1080..1110 | 93 |
| `dataset/chute02/cam8.avi` | 350..441 | 350..441 | 381..411 | 92 |
| `dataset/chute03/cam8.avi` | 560..621 | 560..621 | 591..621 | 62 |
| `dataset/chute04/cam8.avi` | 313..405;660..721 | 313..405;660..721 | 344..374;660..690 | 155 |
| `dataset/chute05/cam8.avi` | 309..370 | 309..370 | 309..339 | 62 |
| `dataset/chute06/cam8.avi` | 621..651;672..722;729..759 | 621..651;672..722;729..759 | 672..722 | 113 |
| `dataset/chute07/cam8.avi` | 463..524 | 463..524 | 494..524 | 62 |
| `dataset/chute08/cam8.avi` | 296..357 | 296..357 | 327..357 | 62 |
| `dataset/chute09/cam8.avi` | 594..686 | 594..686 | 625..655 | 93 |
| `dataset/chute10/cam8.avi` | 485..567 | 485..567 | 516..536 | 83 |
| `dataset/chute11/cam8.avi` | 443..535 | 443..535 | 474..504 | 93 |
| `dataset/chute12/cam8.avi` | 569..658 | 569..658 | 600..658 | 90 |
| `dataset/chute13/cam8.avi` | 700..730;841..871 | 700..730;841..871 | 841..871 | 62 |
| `dataset/chute14/cam8.avi` | 1005..1066 | 1005..1066 | 1005..1035 | 62 |
| `dataset/chute15/cam8.avi` | 724..785 | 724..785 | 755..785 | 62 |
| `dataset/chute16/cam8.avi` | 383..413;821..851;899..929 | 383..413;821..851;899..929 | 899..929 | 93 |
| `dataset/chute17/cam8.avi` | 359..389;753..783 | 359..389;753..783 | 753..783 | 62 |
| `dataset/chute18/cam8.avi` | 607..637;648..678 | 607..637;648..678 | 648..678 | 62 |
| `dataset/chute19/cam8.avi` | 440..470;488..518;520..610 | 440..470;488..518;520..610 | 520..610 | 153 |
| `dataset/chute20/cam8.avi` | 350..380;400..430;545..665 | 350..380;400..430;545..665 | 545..665 | 183 |
| `dataset/chute21/cam8.avi` | 538..568;868..898 | 538..568;868..898 | 868..898 | 62 |
| `dataset/chute22/cam8.avi` | 770..800;806..836 | 770..800;806..836 | 806..836 | 62 |
| `dataset/chute23/cam8.avi` | 663..693;1520..1580;1662..1692;3574..3604;4106..4136 | 663..693;1520..1580;1662..1692;3574..3604;4106..4136 | 1520..1580;3574..3604 | 185 |
| `dataset/chute24/cam8.avi` | 335..3405:10 | 335..3405:10 | — | 308 |

## Le2i

Subtract one from each filename number to obtain its decoder index.

### Le2i training (131 files, 50,033 frames)

| Source AVI | Filename numbers | Decoder indices | Fall frames | Count |
|---|---|---|---|---:|
| `Coffee_room_01/Videos/video (1).avi` | 5..157 | 4..156 | 48..80 | 153 |
| `Coffee_room_01/Videos/video (2).avi` | 1..306 | 0..305 | 192..219 | 306 |
| `Coffee_room_01/Videos/video (3).avi` | 6..304 | 5..303 | 223..261 | 299 |
| `Coffee_room_01/Videos/video (4).avi` | 4..207 | 3..206 | 123..155 | 204 |
| `Coffee_room_01/Videos/video (6).avi` | 1..239 | 0..238 | 136..165 | 239 |
| `Coffee_room_01/Videos/video (9).avi` | 1..206 | 0..205 | 93..125 | 206 |
| `Coffee_room_01/Videos/video (11).avi` | 1..483 | 0..482 | 375..404 | 483 |
| `Coffee_room_01/Videos/video (12).avi` | 1..182 | 0..181 | 53..75 | 182 |
| `Coffee_room_01/Videos/video (14).avi` | 1..176 | 0..175 | 52..76 | 176 |
| `Coffee_room_01/Videos/video (15).avi` | 1..140 | 0..139 | 48..73 | 140 |
| `Coffee_room_01/Videos/video (17).avi` | 1..158 | 0..157 | 20..57 | 158 |
| `Coffee_room_01/Videos/video (19).avi` | 1..213 | 0..212 | 89..129 | 213 |
| `Coffee_room_01/Videos/video (20).avi` | 1..444 | 0..443 | 330..375 | 444 |
| `Coffee_room_01/Videos/video (22).avi` | 1..229 | 0..228 | 125..140 | 229 |
| `Coffee_room_01/Videos/video (23).avi` | 1..311 | 0..310 | 209..244 | 311 |
| `Coffee_room_01/Videos/video (24).avi` | 1..267 | 0..266 | 209..235 | 267 |
| `Coffee_room_01/Videos/video (25).avi` | 1..262 | 0..261 | 137..179 | 262 |
| `Coffee_room_01/Videos/video (26).avi` | 1..278 | 0..277 | 197..227 | 278 |
| `Coffee_room_01/Videos/video (27).avi` | 1..253 | 0..252 | 163..196 | 253 |
| `Coffee_room_01/Videos/video (28).avi` | 1..175 | 0..174 | 59..90 | 175 |
| `Coffee_room_01/Videos/video (29).avi` | 1..328 | 0..327 | 297..328 | 328 |
| `Coffee_room_01/Videos/video (30).avi` | 1..145 | 0..144 | 80..104 | 145 |
| `Coffee_room_01/Videos/video (34).avi` | 1..415 | 0..414 | 331..357 | 415 |
| `Coffee_room_01/Videos/video (35).avi` | 1..231 | 0..230 | 74..106 | 231 |
| `Coffee_room_01/Videos/video (36).avi` | 1..1203 | 0..1202 | 1088..1116 | 1203 |
| `Coffee_room_01/Videos/video (37).avi` | 1..206 | 0..205 | 57..82 | 206 |
| `Coffee_room_01/Videos/video (39).avi` | 1..157 | 0..156 | 49..75 | 157 |
| `Coffee_room_01/Videos/video (40).avi` | 1..350 | 0..349 | 259..292 | 350 |
| `Coffee_room_01/Videos/video (41).avi` | 1..382 | 0..381 | 267..292 | 382 |
| `Coffee_room_01/Videos/video (44).avi` | 1..133 | 0..132 | 54..86 | 133 |
| `Coffee_room_01/Videos/video (46).avi` | 1..292 | 0..291 | 165..187 | 292 |
| `Coffee_room_01/Videos/video (47).avi` | 1..729 | 0..728 | 625..658 | 729 |
| `Coffee_room_01/Videos/video (48).avi` | 1..779 | 0..778 | 654..686 | 779 |
| `Coffee_room_02/Videos/video (49).avi` | 1..492 | 0..491 | 427..454 | 492 |
| `Coffee_room_02/Videos/video (50).avi` | 1..1954 | 0..1953 | 1816..1852 | 1954 |
| `Coffee_room_02/Videos/video (53).avi` | 26..383 | 25..382 | 261..289 | 358 |
| `Coffee_room_02/Videos/video (55).avi` | 1..323 | 0..322 | 217..244 | 323 |
| `Coffee_room_02/Videos/video (56).avi` | 1..431 | 0..430 | 301..328 | 431 |
| `Coffee_room_02/Videos/video (57).avi` | 1..563 | 0..562 | 447..492 | 563 |
| `Coffee_room_02/Videos/video (58).avi` | 1..311 | 0..310 | 177..211 | 311 |
| `Coffee_room_02/Videos/video (60).avi` | 1..275 | 0..274 | 129..157 | 275 |
| `Coffee_room_02/Videos/video (61).avi` | 2..1314 | 1..1313 | — | 1313 |
| `Coffee_room_02/Videos/video (64).avi` | 1..212 | 0..211 | 137..162 | 212 |
| `Coffee_room_02/Videos/video (65).avi` | 1..711 | 0..710 | — | 711 |
| `Coffee_room_02/Videos/video (66).avi` | 1..298 | 0..297 | — | 298 |
| `Coffee_room_02/Videos/video (68).avi` | 1..800;802..1607 | 0..799;801..1606 | — | 1606 |
| `Coffee_room_02/Videos/video (69).avi` | 1..1283 | 0..1282 | — | 1283 |
| `Coffee_room_02/Videos/video (70).avi` | 1..211;309..839 | 0..210;308..838 | — | 742 |
| `Home_01/Videos/video (3).avi` | 1..240 | 0..239 | 122..137 | 240 |
| `Home_01/Videos/video (4).avi` | 1..240 | 0..239 | 149..164 | 240 |
| `Home_01/Videos/video (5).avi` | 1..192 | 0..191 | 109..125 | 192 |
| `Home_01/Videos/video (6).avi` | 1..192 | 0..191 | 116..140 | 192 |
| `Home_01/Videos/video (7).avi` | 1..216 | 0..215 | 139..154 | 216 |
| `Home_01/Videos/video (8).avi` | 1..285 | 0..284 | 125..139 | 285 |
| `Home_01/Videos/video (13).avi` | 1..240 | 0..239 | 156..167 | 240 |
| `Home_01/Videos/video (15).avi` | 1..238 | 0..237 | 170..184 | 238 |
| `Home_01/Videos/video (16).avi` | 1..264 | 0..263 | 186..199 | 264 |
| `Home_01/Videos/video (17).avi` | 1..240 | 0..239 | 154..169 | 240 |
| `Home_01/Videos/video (19).avi` | 1..192 | 0..191 | 129..139 | 192 |
| `Home_01/Videos/video (20).avi` | 1..216 | 0..215 | 147..158 | 216 |
| `Home_01/Videos/video (21).avi` | 1..216 | 0..215 | 148..156 | 216 |
| `Home_01/Videos/video (22).avi` | 1..240 | 0..239 | 151..160 | 240 |
| `Home_01/Videos/video (23).avi` | 1..240 | 0..239 | 165..173 | 240 |
| `Home_01/Videos/video (24).avi` | 1..192 | 0..191 | 131..142 | 192 |
| `Home_01/Videos/video (26).avi` | 1..216 | 0..215 | 130..141 | 216 |
| `Home_01/Videos/video (27).avi` | 1..240 | 0..239 | 168..175 | 240 |
| `Home_01/Videos/video (28).avi` | 1..216 | 0..215 | 169..180 | 216 |
| `Home_01/Videos/video (29).avi` | 1..271 | 0..270 | 159..170 | 271 |
| `Home_01/Videos/video (30).avi` | 1..192 | 0..191 | 123..138 | 192 |
| `Home_02/Videos/video (31).avi` | 1..312 | 0..311 | 200..216 | 312 |
| `Home_02/Videos/video (33).avi` | 1..192 | 0..191 | 127..140 | 192 |
| `Home_02/Videos/video (34).avi` | 1..240 | 0..239 | 157..170 | 240 |
| `Home_02/Videos/video (35).avi` | 1..216 | 0..215 | 136..149 | 216 |
| `Home_02/Videos/video (37).avi` | 1..240 | 0..239 | 129..144 | 240 |
| `Home_02/Videos/video (38).avi` | 1..192 | 0..191 | — | 192 |
| `Home_02/Videos/video (39).avi` | 1..192 | 0..191 | — | 192 |
| `Home_02/Videos/video (41).avi` | 1..240 | 0..239 | — | 240 |
| `Home_02/Videos/video (42).avi` | 1..168 | 0..167 | — | 168 |
| `Home_02/Videos/video (43).avi` | 1..168 | 0..167 | — | 168 |
| `Home_02/Videos/video (44).avi` | 1..314 | 0..313 | — | 314 |
| `Home_02/Videos/video (46).avi` | 1..264 | 0..263 | — | 264 |
| `Home_02/Videos/video (47).avi` | 1..288 | 0..287 | — | 288 |
| `Home_02/Videos/video (48).avi` | 1..240 | 0..239 | — | 240 |
| `Home_02/Videos/video (49).avi` | 1..312 | 0..311 | — | 312 |
| `Home_02/Videos/video (51).avi` | 1..264 | 0..263 | — | 264 |
| `Home_02/Videos/video (52).avi` | 1..216 | 0..215 | — | 216 |
| `Home_02/Videos/video (53).avi` | 1..216 | 0..215 | — | 216 |
| `Home_02/Videos/video (56).avi` | 1..360 | 0..359 | — | 360 |
| `Home_02/Videos/video (58).avi` | 1..336 | 0..335 | — | 336 |
| `Home_02/Videos/video (60).avi` | 1..312 | 0..311 | — | 312 |
| `Lecture room/video (2).avi` | 52..506 | 51..505 | 375..406 | 455 |
| `Lecture room/video (3).avi` | 62..623 | 61..622 | 451..495 | 562 |
| `Lecture room/video (4).avi` | 109..402 | 108..401 | 270..298 | 294 |
| `Lecture room/video (5).avi` | 91..389 | 90..388 | 265..283 | 299 |
| `Lecture room/video (6).avi` | 37..285 | 36..284 | 162..193 | 249 |
| `Lecture room/video (7).avi` | 43..337 | 42..336 | 224..256 | 295 |
| `Lecture room/video (8).avi` | 70..722 | 69..721 | 587..621 | 653 |
| `Lecture room/video (9).avi` | 93..935 | 92..934 | 770..813 | 843 |
| `Lecture room/video (10).avi` | 50..493 | 49..492 | 341..376 | 444 |
| `Lecture room/video (11).avi` | 100..363 | 99..362 | 239..282 | 264 |
| `Lecture room/video (14).avi` | 64..428 | 63..427 | 320..359 | 365 |
| `Lecture room/video (15).avi` | 98..549 | 97..548 | — | 452 |
| `Lecture room/video (19).avi` | 54..766 | 53..765 | — | 713 |
| `Lecture room/video (20).avi` | 1..254 | 0..253 | — | 254 |
| `Lecture room/video (22).avi` | 94..962 | 93..961 | — | 869 |
| `Lecture room/video (23).avi` | 83..530 | 82..529 | — | 448 |
| `Lecture room/video (24).avi` | 127..1302 | 126..1301 | — | 1176 |
| `Lecture room/video (25).avi` | 1..312 | 0..311 | — | 312 |
| `Office/video (1).avi` | 92..415 | 91..414 | 288..327 | 324 |
| `Office/video (2).avi` | 90..259 | 89..258 | 151..180 | 170 |
| `Office/video (3).avi` | 1..467 | 0..466 | 346..373 | 467 |
| `Office/video (4).avi` | 1..320 | 0..319 | 183..212 | 320 |
| `Office/video (7).avi` | 1..217 | 0..216 | 110..154 | 217 |
| `Office/video (8).avi` | 79..419 | 78..418 | 290..331 | 341 |
| `Office/video (9).avi` | 29..206 | 28..205 | 61..108 | 178 |
| `Office/video (11).avi` | 39..193 | 38..192 | 82..112 | 155 |
| `Office/video (12).avi` | 1..298 | 0..297 | 190..219 | 298 |
| `Office/video (13).avi` | 108..792 | 107..791 | 662..692 | 685 |
| `Office/video (14).avi` | 10..173 | 9..172 | 70..110 | 164 |
| `Office/video (15).avi` | 1..318 | 0..317 | 222..252 | 318 |
| `Office/video (16).avi` | 1..428 | 0..427 | 238..276 | 428 |
| `Office/video (17).avi` | 22..217 | 21..216 | 105..150 | 196 |
| `Office/video (18).avi` | 83..713 | 82..712 | — | 631 |
| `Office/video (22).avi` | 10..211 | 9..210 | — | 202 |
| `Office/video (23).avi` | 127..1146 | 126..1145 | — | 1020 |
| `Office/video (25).avi` | 119..988 | 118..987 | — | 870 |
| `Office/video (26).avi` | 30..489 | 29..488 | — | 460 |
| `Office/video (27).avi` | 32..791 | 31..790 | — | 760 |
| `Office/video (30).avi` | 139..1158 | 138..1157 | — | 1020 |
| `Office/video (31).avi` | 9..173 | 8..172 | — | 165 |
| `Office/video (32).avi` | 93..529 | 92..528 | — | 437 |

### Le2i evaluation (59 files, 20,872 frames)

| Source AVI | Filename numbers | Decoder indices | Fall frames | Count |
|---|---|---|---|---:|
| `Coffee_room_01/Videos/video (5).avi` | 1..181 | 0..180 | 129..161 | 181 |
| `Coffee_room_01/Videos/video (7).avi` | 1..174 | 0..173 | 96..126 | 174 |
| `Coffee_room_01/Videos/video (8).avi` | 1..258 | 0..257 | 157..182 | 258 |
| `Coffee_room_01/Videos/video (10).avi` | 1..362 | 0..361 | 211..238 | 362 |
| `Coffee_room_01/Videos/video (13).avi` | 1..244 | 0..243 | 96..115 | 244 |
| `Coffee_room_01/Videos/video (16).avi` | 1..177 | 0..176 | 46..65 | 177 |
| `Coffee_room_01/Videos/video (18).avi` | 1..269 | 0..268 | 154..184 | 269 |
| `Coffee_room_01/Videos/video (21).avi` | 1..182 | 0..181 | 85..101 | 182 |
| `Coffee_room_01/Videos/video (31).avi` | 1..265 | 0..264 | 158..176 | 265 |
| `Coffee_room_01/Videos/video (32).avi` | 1..305 | 0..304 | 206..229 | 305 |
| `Coffee_room_01/Videos/video (33).avi` | 1..227 | 0..226 | 87..116 | 227 |
| `Coffee_room_01/Videos/video (38).avi` | 1..352 | 0..351 | 237..260 | 352 |
| `Coffee_room_01/Videos/video (42).avi` | 1..159 | 0..158 | 111..131 | 159 |
| `Coffee_room_01/Videos/video (43).avi` | 1..718 | 0..717 | 632..662 | 718 |
| `Coffee_room_01/Videos/video (45).avi` | 1..215 | 0..214 | 100..129 | 215 |
| `Coffee_room_02/Videos/video (51).avi` | 12..203 | 11..202 | 76..117 | 192 |
| `Coffee_room_02/Videos/video (52).avi` | 1..215 | 0..214 | 87..113 | 215 |
| `Coffee_room_02/Videos/video (54).avi` | 7..251 | 6..250 | 157..179 | 245 |
| `Coffee_room_02/Videos/video (59).avi` | 1..251 | 0..250 | 134..157 | 251 |
| `Coffee_room_02/Videos/video (62).avi` | 1..282 | 0..281 | 175..194 | 282 |
| `Coffee_room_02/Videos/video (63).avi` | 1..596 | 0..595 | — | 596 |
| `Coffee_room_02/Videos/video (67).avi` | 17..338 | 16..337 | — | 322 |
| `Home_01/Videos/video (1).avi` | 1..264 | 0..263 | 144..164 | 264 |
| `Home_01/Videos/video (2).avi` | 1..240 | 0..239 | 120..137 | 240 |
| `Home_01/Videos/video (9).avi` | 1..296 | 0..295 | 149..163 | 296 |
| `Home_01/Videos/video (10).avi` | 1..312 | 0..311 | 135..150 | 312 |
| `Home_01/Videos/video (11).avi` | 1..312 | 0..311 | 137..170 | 312 |
| `Home_01/Videos/video (12).avi` | 1..216 | 0..215 | 161..173 | 216 |
| `Home_01/Videos/video (14).avi` | 1..288 | 0..287 | 186..199 | 288 |
| `Home_01/Videos/video (18).avi` | 1..216 | 0..215 | 135..149 | 216 |
| `Home_01/Videos/video (25).avi` | 1..213 | 0..212 | 173..182 | 213 |
| `Home_02/Videos/video (32).avi` | 1..192 | 0..191 | 87..99 | 192 |
| `Home_02/Videos/video (36).avi` | 66..192 | 65..191 | 124..139 | 127 |
| `Home_02/Videos/video (40).avi` | 1..240 | 0..239 | — | 240 |
| `Home_02/Videos/video (45).avi` | 1..216 | 0..215 | — | 216 |
| `Home_02/Videos/video (50).avi` | 1..312 | 0..311 | — | 312 |
| `Home_02/Videos/video (54).avi` | 1..216 | 0..215 | — | 216 |
| `Home_02/Videos/video (55).avi` | 1..216 | 0..215 | — | 216 |
| `Home_02/Videos/video (57).avi` | 1..240 | 0..239 | — | 240 |
| `Home_02/Videos/video (59).avi` | 1..216 | 0..215 | — | 216 |
| `Lecture room/video (1).avi` | 40..285 | 39..284 | 160..204 | 246 |
| `Lecture room/video (12).avi` | 128..675 | 127..674 | 572..606 | 548 |
| `Lecture room/video (13).avi` | 158..415 | 157..414 | 297..339 | 258 |
| `Lecture room/video (16).avi` | 40..782 | 39..781 | — | 743 |
| `Lecture room/video (17).avi` | 101..464 | 100..463 | — | 364 |
| `Lecture room/video (18).avi` | 75..974 | 74..973 | — | 900 |
| `Lecture room/video (21).avi` | 48..722;781..1020 | 47..721;780..1019 | — | 915 |
| `Lecture room/video (26).avi` | 56..969;1170..1429 | 55..968;1169..1428 | — | 1174 |
| `Lecture room/video (27).avi` | 1..220 | 0..219 | — | 220 |
| `Office/video (5).avi` | 81..238 | 80..237 | 133..151 | 158 |
| `Office/video (6).avi` | 39..415 | 38..414 | 308..349 | 377 |
| `Office/video (10).avi` | 1..269 | 0..268 | 155..188 | 269 |
| `Office/video (19).avi` | 27..315 | 26..314 | — | 289 |
| `Office/video (20).avi` | 15..529 | 14..528 | — | 515 |
| `Office/video (21).avi` | 13..392 | 12..391 | — | 380 |
| `Office/video (24).avi` | 1..816 | 0..815 | — | 816 |
| `Office/video (28).avi` | 25..495 | 24..494 | — | 471 |
| `Office/video (29).avi` | 1..1151 | 0..1150 | — | 1151 |
| `Office/video (33).avi` | 68..622 | 67..621 | — | 555 |
