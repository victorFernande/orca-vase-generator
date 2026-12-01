# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy>=1.26"]
#
# [tool.orcaslicer.plugin]
# id = "orca-vase-studio"
# name = "Orca Vase Studio"
# description = "Parametric 3D Vase & Planter Studio with X-Ray Wall Calipers & 1-Click Plater | Estudio 3D de Vasos e Cachepos"
# author = "Orca Vase Studio"
# version = "1.3.4"
# ///

from __future__ import annotations

import sys as _orca_init_sys
import types as _orca_init_types
if __name__ not in _orca_init_sys.modules:
    _orca_init_sys.modules[__name__] = _orca_init_types.ModuleType(__name__)

# ===========================================================================
# MODULE: vase_studio.language_packs
# ===========================================================================

"""Discover data-only offline language packs in source, wheels and standalone bundles.

This module is self-contained so future Studio plugins can use the same format
without importing another plugin. Catalogs never contain executable code.
"""
pass  # [bundled] hoisted __future__ import

import base64
import json
from pathlib import Path
import re
import zlib

_BUNDLED_LANGUAGE_PACKS = json.loads(zlib.decompress(base64.b85decode('c-qvxd2<v;wm1A$%8t0#I0ocd?tR|~JMN7T0%INnW)S0<@jp+Lx~ru!-BmqR-C}V#0!d!LfbqU>*o+Nku(8?19&tOK|HW4rSrYs;&qsLA@0`r4tg5W)7O25*+_^?wm6glMlV{8P<$3ARcIVM2UwSmIO?fT%e@}Z+?1#alPyTNGqqVT^J^CcxuYWXfJN~ryzXP|0M?1r))1B=0zK`iu-H*Ilhd+9>*@@^$7}dS#(I<bq{?Sh4265BH+Ze5kciV0H*6B?7vD1#i7wJp-Y_uKvZsd4z$CIa>kg6H)M(xOtJ!d=G<X@f_)ZGo#2YNf@w(<PwFlxE<d$+f*(~Uf8M*ZocbANW5P3Pa8osl1)p{*^dBaVCDp#Gior`N#;`Y-*=*+QRr(SCYGe|eGbI(6y>(W4on)Nh<|cN&f3kLI+CL8~Xp@6l!xT?y;_#dFc58~8PPLVxwXra$@d7B6ghorquH@7`(r;8#1FZqT9Gpf_VKO-{RaAy&=Q>DhL#%Rl|*RM_=8M7V!<e!s~X>qgQIdQOjBdWuIby+i4yUzaNNU+W)znuyvU8k%3rC)@n#$jf}_{PVSU(k61xFbSI?chZ@1gL>189bt^-ekTlQ!cmhGr`-)Br{M?QhE6x|oLJR0K?L4A0*;7i{-~52J8rZ09sLuy{521XY6`oK`(hVG!q};WK_?2)raR&K`@#|3l|4b&iJkws?2I-2+8(Edt~;I3aqD${hgX}z?nKkuP(z6)B7btKBY!(S=<icMxg>oRd985TGrQNOhC|)J-?|=pS!3e0pP)wk8ZkaGHd^Vnn;|NuQcp~T9b!QykWckeS*bcg$G3a&l(Wl=!)8~lD*4g-j=yo8?QV0*WuB_J&gPaExy`ym6TSzN;!%Oku{?Ag6ydc&{jG%^BHdWi1zV4KQSa-PPZj8QD7W3k%=~%Er~gt3x5bP}tG(tCH@eP7TFy0epo0}S7Pi}7L=VH@02o64aK^$3Vw=rzEu41iSZDwD%lH1_{AI%~cfa$5!wYiVZk7w(niq5)r!Tq0F4qq?{Dq3_bR&<Jn<~`1TJ!7S;}|ayh<Iz#dB$@)Ew}Bg`=4|8db``^^_jfq=azO$TH>Pb9(P(TXUuK-ZCN4wXpHC*(+jEX?@1F<lkt1~qyIemq4Q^&&_*OO62J9K{ogN--5^Op<Bj-B`n5A6sTfRwK06@yu%<T?as7Qlv~gMx8z%N|z`yir8$ESsNy<wWXYPdG^gH`meCeNcmxsede!_XW8HQ+35tJTu1OC4E5ec(yXUf?aMyQ>BKi!Q&`pN9F$!~c9)IjX4YqdaPdD6S+sV88SeI_*$+Hdcj*hjB7$DI-9X}?LdV8N^Z3>~}yOOj9xCYvI!BcDX#WLJdib6r|?dcHRAqaOh}HRev!Xi1*wQQ-l`i$`i)PZI}nYY{aCLhKIPEQH&5yO9<^*aD-vF<w6Hcbw;aZ!c5+Z(X+@vEcsaXS2>&6vpv}anWle-B2k%C*|ci%$U%WZc~+i-itc4n3^c+tlJrd4ZrC*e|<djSyE`-PA{SYcn{uq=a%zK82JaN@AUEohXiYl*dGeO`Okm*=fQV>_uJq8n=BJ5`ZV#4oBe=`(%Lo((+mXDBuv{N&z5F5K?Qg3_2Ui?HhHr<j6|$R5nj}-2|sX2B03h0>d5QfiD}QrT<!8FCcHYcT32{@%ne9Z5VO)VQr@QWqdA@C+MXjN9y?kQx>CfSByr<x^4(S#)LBoaPh6SJF|XO|Hc6g70gBRy{;-KfS>Yi%R-dGf$&=?jALhrS^e+i(kCr+0jOewFUq7Cj3D32?z=r@4u2<{k-<{D3nmQW4X8zp~iTY>4CMhfDd159!XO6{J^dNMetA!-Pd9I}rYE`}+Z~N#Ij0tDm??}l89t$xt6liV8OL;!!KF)T;UUz@&?D4#|Lz5ObEnd0AmLuc4w>jQE7*s3;p{|?>TEe6SslW73s9qCwP&n86MAvWDNo6{uUHrN;fq_gkL(+VEr@|O|vh9$WCaQ_v?`JI@gF7Q<-N+xdKmGWK^DO#>=bdnpma}MZhwPQw9{PqTVe~R~i0b=!6pvtroy?#oN#Qu%7Iz_(-qgA;hUiA<^iE4ZNEJA3YQkw?8PvnHBSdF6J6tFBVD1Su!u1Zb5mA*!Oh#tM6V4Zl!GV42K9Z%-lSRsqrR1PNXPu&hP$xz&ABUdjhPnD0EeL1t6U<a1ZgbQ8B=v~&gH%s8fYh4|Olo$70J*v+L5JECEU<+;UFPBl?E9oM&fQic*~lIL=fU^n`@KG~y3olP+xFb}=1nwqo@<OveFG6hHDQ)UiDpcxC%L9{zFKb0?|m0?&1#xs*N=K9$Q)~_ZaYtJ9(!hV({oN6v%^EvT7WA7!T)*qkn>XTvO{9M9Xnyed8xVgWhi4BG4zu|+UX^~jz<uus`PZ&glZ->Hj1+nGm5LqTP-fofZ}l0aa->G5hm%5@W27$+Lwaxz{^x*9cfz{+Dm&|e(*90Q~JZ*_p&46z^sefZ9wTrbv3so)omo>eUQr5KdPh$ee=>@H8jYK^moFEW)V$$vlxw+Rpyh<OVg?tJrczkCJ(tB$eAq$iWy}f!;AtVyGq{E(DlF!B4t0ZmC=gWXovN;(F`j(tqA|idFg<vt6l57oY#aeSPCeCo*PG6zjPqiet}X2LZv0t)QrIhW%&ag>9*Q#D#GP4$?tB5?EWxl_>-he*&-ho(Lo|S_E^_(8Fpt#bQvWez=LUD{L5AtlH6A<|K+dFxaYRmFD5(a0DU(W#;l`s5B~C3-8$L)t#)c2k3;#xru17rH>h8raLa{_(o*)*7MEOkktyU)kzFteb(mPP|BGJp!xr9q{1<!MZYMRk(l4J0#ohxgdFdwKz_$>iY`o=?V47(9L7kQrnS4Hk>r@nWC#SSHmTGAYlL_`D$w?Y)UAHmCZs1<OLw+XJLofG0qsKmsP0T|l>?UFky898slq65mn`B=z#+r6vro_GTu&ZNuUXavJ(!xjgsb*4+q+%TM=qAW?B$3C})2efNSK;A1#8jrhe}oyc12d4kOsBRVqm0-jO!`mmFd0zLl=K9p^w^<er$lJ9$sJ{323K@9wME95Q}dg>vs@i@&ZVzOE5$DOI#i+x!kY%sCdKEnj289t`wgTR{YFSmBsn53S;8I+^sPay*+taD?bN0~!erL@jUOd03~?SJK7sfqY!CfLm4;Q|QO}8$6W(ez_d797P;Cl6HETyD4B7KltKtb!Q6t)*`i*dv^J14hZlW}CZHK7uW|>wrO=5$wZVbU+EiZOer7r8U5pj5_8{B1O?V|l;q`SPf*P)Rr^B42UHPZ}h9v`Q^@;K5}OV)UYKi|x2S9;`PbX-GP5>~n>Vh9WNcC`6|-|1V}ZsuEM%ZWr7^P^gmqc-#hEMa;@N@>FujvYWf!E21=spHlV$Wt%a=vf!DyRfh3d36Nke6b^8974->TV$ucG_mjH-iI$u?C1Zow0-;$?othcHPi)(y?hC=g|L?GpNZ$y2_-7Wlp0mCulE&`3AR3mV5m^MKd7l*n?!CW->S$9Q<;`|jeJ0shek(uoCVsCQ_W<esk&8#q=gXVe3?35_gnGHkEc<?w5GI~x?B7p<3Kn34(z~AsEe6|eI)Bziw1zKaZ`$V>O;_N=dP_gc8_k{wi!C<-Q8QaKL?32x@*VQ9a})f-J5sxUhmD}>DaEVySI*wf^Wul^^Vcs&vCplAS)XkYD>(3Y@caxKgm9SlCAO`;dF>+ArsJV_0E#F$i{g+d?byK#)v~clEhBwcXK*qsS?xTA!0qk&ZMl;dJ^EntdBjjb*Gbr9XXuHLRbp3g^#&3gOL2qBka(_<$cD3XvBz{ye|1E6b^<0htU((*yQ)VMtqg!o>DLyJqRFsAw)o443k3AjI#^z>$I`7)SpQMbV}PBBLY+Tq+CgDX2BigHI;U4rx({kGPotIL4;|O*X?rrCh<=(Op?W}DznRPIU7BiKaiJHd?N~<(C>GK&Ha-Qc0Tmpy5Ihn$dSiYuqoyyL((Z!DAeyCH$L1Il2!?5s<jcq!5Dlw=0Zlp`an>JmSSl%Qx$;P(7}<?vbscSSZI;`v|IO5OGrwm76k}VSu%7~fJntjp7EO86CE!}f+YMRq;WPS^x<ss+U(UK;6udF6p+Y=Dl<l8>Nx8*K_GPYgS>z25`CnsJjS1otKxt5>m<{ka5i;2`<=1<BH6dO(IlpKI)*7h{T43@D~wiO#~Gh;qqdrg9b_`qy#vfx9Oh6JmyQZEmV|2bjP0BP@yJxeib`h*5u9Yyqpfz+@4!Ytq&Z-&N~RGdn_e)<CC5S*CG7bb)2JKU7EZ8TxUF}70zp7b-t+M9ScG&TmN#(A+x>lPf6#-57xlgmYCcBUg&fws8{fkbz0o-Kd27WrddCGaLrdR1?bb+)>9Osi&QA+%bO0(=5vbT1jllXCSMM}pPjMQK<EU6dgx$Wxl1HftnkYSXE<`hj4wzH-JgF5l7*0e=WA7rXXuRW2PKr42V)DS12fa=`f7}d=<+`szV+N^F(ix||d1m(wdZ&?0F6nb*e{)PvTyyF+c{J80nOGea)5C)%nW*cYBcFoQ2TKZUCqyJ-JPr+xdt#xj!*3%Lh7g$Wy}|0lRU87-wsX4bCAhJTt$()N#ZDhj>~v4Be0BnNPmv*^2uyX+A4*Ur!GBdR$Cb;9he?bXf$wp*;hE8I_M|*>4?;GeQnyFM0G4O(YRiK__t>S3B^2P5N_`aK6-*ZRF1PM?<3xjC8v{i~$zfmt?O_*;2`k3;R&ph1%A1~xeH+;<ZBDulFQ9-&m6);e1r$bJxf(h}l`7Cx`PaqziZm5h+bAiWOo&CIii@#8Qau%C5j#qW+#8K**rlqWhfO2;Oxgm@n~FknXqg2bnII5=5FgJF*CVb#^>ulK;H|%g@s!`faLXgnNf~p+aR`}LT+MHI#){kS2R=Di(EPi*O`rE6@Gm(6$s1R=55aL7h1&5=oF`-Fmu8?NyT-~9Qd>vQkTW|;D>!C(yFrEHpV>bV`E`-dU0ReK5ppqhO0=Ng7Vg~uP3|OH&?HFr#~mJwC=Q}4WFmt3x-^<}Tg1TB$_wPUrJIE5h9aJCCnugKfH$%|wm5gX*e%?~V+?quD>mFoq==>LcCSve8WFpCZs1V&r--~Tc4vbI%y0dkXyLKYCbtnQqo%aPlu~k$-)<ug;0KT%61*nv;X&2A0c>q@+rk=JsdXc47sVs8GeOfwdJ*P0?<%`eC$v5}*$r}hK}e~W<qo-^b>=ybKH!?@)0P`Sc*P?u=>53uOl!I7W;nM2&XstDL$-&@9!Y~7NOBySO|K&zB`bhB8c)$w>~)$XF1fSJ<h(00t@R3(?42OZS3>}UWSVDK3)J%8y3}%~cYztHN%nn6y^g~c=^J#pMgu~R$M<?(8)VhwY|wbgC}&D?SFvZ%=#Vo3B9a~o11eSHO|w`w%|=+C6GwnFCJ8~+-r1llJ;Yv9U3E5A5qYXHlp15P)1+6U-Odz^gBUdy%}0&bWsy3eTA~dwtRiQP>7Fj^HuGPN)h^SI^(>-KlgY^om#0%Je8+7vhr$XVGs|y=Ms?`%v?y%y4r^FeystS$j?IR;b^w_dc`Irfn@|~sga-tk0aI|aE5bGl`F%CsEsHy0z=sWF+bT@XjX2cPv;jZmM%mm#jlO0<JaVG2Mv8R0+pNik8~V8u<}euo0Rni_KG-Wgo1y2JXiTbkFS{@3;v~_ZL`DN{2l=!RXEeOlh<V_IycAU_ksO5bq#mIdvF8M7EljMk24r`}VF#W!%2??NAJQ7B?<c+|VN31l=$8_c+{tY4PY2J?*Orc3)kzqTdkTq~M3ZPXqpqw#M8(iE)qK56^{-bkKK#}pN{RO&PN1S*HB#H1kdJI^>blJh6YMiiB@(%<c7ZugiH_j7i_=lsC?Y-Q;K+v%)pN)WBvz(*-wTUsBsqoSCNf<0E_5cy{nU#G+LXj@6mDpU%A_vgz(h<dbb`ZK9K`HOrHBBuHq^QuT9WN_-Ll-*i$_8M60?Y>!o4+^sl*(6n5=aSm4?p8cVthWJG+xwZ@Ff*O}7otMyShmBd{TMD6K8TY-(;BlK|p2n%+L4c<jk~XRBeuUYF;7uRGyyi0MBL!kT37@a#hf5#f|VqBX%nAC_r|2iVYR@sXBHSD6FS3hQ~+;|@n+LAR75Q!MMqmJY`!c5WM`7RV?Wk<(~V+i`2O`06+^(1y~BMI_2<kGm5*&FRKHm?Ed5rb6(nBOD$m!g5GDCht8IS?Nx8wa9dX-f7~>snq?Tb~=7uL8<!ik+i^i30%tJeGAF2aKo;Uq#n2yQAUnkDKXH2;AC=!o%PN{6uNaVMz>k_qV>!a%-N*0$o>akOSe&v(xj8zK!gU+p_rCRM~$FOglFz!`mT4NjEE12M<!WzVWs*m;%I@W({XQ-XOh~8J=ocaCqSN&b{OebH^8xi#6KaW!fp$A+u0#UbasR-Hd@mohugrPwA|rk(me9P!au?8XXmTo9^k;?E{~t=^3n&f*O72V$L-275`IR8D2`&utMn&=61-c!d&=XUjEbU(oQ}tB^0v(`vJ5+TyTvD8faBb~6Quv-%+Ox#R_zE8k@WPI4F}XWtNnJe_v;d1C5sS|=vd^483$*wkSOyco{P|a8s<ajab#p9LoB?&GdY2#;<2P@u-yV(=is;;srf**z~QKp5NeV(Bh%HJ_PxE2v#oXSA5+VXhH{8W@z-Sx4VUbBeky;-UW8ikiBH13DXzy~{_50?qfRfmFFX63mnJw&O(a4<T!m}f2<cOa8kgYBWgdeBZ$n~ns>@PA9UBz9^-%bjENKY{@@Hv_X$bxWm}ou<Oe75|pDgnY2jH9Hg1%4;!6)sJAu1+ls5ktu+3vplKj*mEzu_mut@Gc`fBxtHoO^u4*(?Wv9<%HsKIZTdg*uUxm{y`|bwnRV%+p{sZj!xSvmxw4iO5Zw8s#ATWBv9dAH%^<G<!fD<1pfGBqciPoD%QtgmsQ}mk#&8o&V6ojM06PG$EC0V*|1lhGb_?W(L#Z3hRZ@B=!6W$3#N1v|y$--I~iqWh0SwuM2Z2#>rB12a+px){$AzW`jWUfy^=6`y`6%ohfQ!Yaj-!qc(Zdm+Kuej_7MPH%JeIx7K5l(!I8EWk{**HZ+R??($=qq6UJA2nVTcOIDQ0hBgTg`pJ7+E_kGwMrxWIsZl&hbJ<m<U0TL9bS$b{pG=|(GH5zsep}tT+Rsse1st9gi!eXx;_CVRKI%Uo>Zq%bN@fA+_>!lGrN4J;<dmZyQ~{Y-;97I>aLl8l0~zUOK6a;RK4ELXHX?<FNGDEiXWGq#o)j&TN?KhU1BQx|VXHdW1ck*HXS%W*U5T4sP{+P1)m!U0FiPbp4$00Kdo7NK#S6O==XU)Tn9dNn=r1i6Y77wrw?5^?%4-wN4d$h}ag_@8XjNva_l)DsTz!z)1C>2bl;apJw=|OMXktUCTf;U{qf17!-a_Mp)#Rg2C+F7cnJuNH9B;dJtlO?~ASavvvS3~OxX>Q^uzFibiQ~*>VER!fl#g^z$?#wmN=>)PzImC0T^1#pykGyQvknK`Ht;b$8mK-o#9j=-|IRw|j2`|}MIPsm(>*g99v}Eqeh*i`MmdMCre&W!&hE31NDKMBwETW}dK@c~y}sYDU!%9zM;<q^3C=EZ-@Qf}R!;q8eNvg#h6?vGiRzI$tghq*Z;Fbq&Os%P@hP7G0wg5+c2WXUp4*TJb*v)KEh$42G383+oF|%N@n#eozAwMx$PlKj?(9TZnnRS-VHc(999`#%(gSjQEcj_SHC{`L29CNSjN~BrDq(!KwnGjQNq}Asm~Nwy`y621P2P-1vrtvRw1b#ny+SGoRx;={q7Kt44-p<diL974ZpddQlwOT_vAQY>)D|kUX3|~?*`Zv$mkO7(c72eA1Z$n`C33uoHzPw`3O{t=1k1#6Y-l9ye%VHsv~Ps^5rA#+VOt%FWftUGjbgjPy|J7M_xz}=kY%UJQYyQhW0p{HeKmw}5@KpQ3Q=XX?S`$73E3^!?$_&>?CRp=5_-PggY8?kBO8l|%aT+0N74^+VxRv?td<4|*I0H88tg{6ajmPc0YEo3+5F}|aCRc#;re_kezZ<5v>fQ*KlywDZyeDyX~|LRwpB=s))_)}Bpb*(=MZ1SU5klbaAY?<;ajJ<jme50(UuAuDI7J;@+NVc(?zt0EFNOr#KHC@bPqirB1qvSkrp1V)9`9ja=;34igpOg156t<s5vK8%|mRf6R{)CbLd2vsBT6F<vF<lOOYC<mDCOc9A5C*8dOtI*k*FMJ86N^?V@b4v2N7VA)1c0#B)MqgvQhW{RF|2EeZA^3ymA>_>qd%T8im?K=BrPU$bg88Ax|dxxmIoGvsHs&^8>m#bl|2wE5;*IE)4BCJfn(BZ;z0%za@QiMc~))uuum7k8Bbs$Tz1n4O&#b<!;9DvooD%`+JhOR1{ar2kv7&yZX=`+zFCEmvyh5=1Epz>y!#T(0^{MoC0`53%VZ9L&--F`dEVIyjfuh^aTTH)H9EoSil~nmVscqQs=oGFMx^z;+p%cx}OZn68Ugv<D3~r5A{pIa3JtAks*jgq2IqFv5jTk!gjqLfZ1L5jSE4VZw8xR0Ue?ovrzvo?Jv1n1ZSrka&_$1l8TAG@MSE?CS-`#=K4ajx#)*bX09m5al5TOu3>&4WHPIL42`OiS~X(@&Yk3KQP5jTfF-bMwdlCt#5S#%9n$Pv96w{WK?q!A3nqE0Mw}tYld37gobnp4e8>d2kMkaJL;V#^H50{7g8oYdezc>;ZFFDA+CIhZLwob<d={xlVl2kLLwyq8_IXgQXn^ErlFcp%;b9QeX{o^h}jrT2jt**_3ZG2DCCV!r_=ksm9|Ij3{7wsBru1a8!SYq%z84}aLnRHq|fPN>bq>R^Ue)UY>{H~V2<}rL_XUHTF<7^%%Tj_wO`b@gMOIRy@P+1)xu9VVL9MXGYCm+(n%z4DoHm=a2CdYEW8XGn<r0eQ=Bh`>&J*875WraI-Z?-;v#JJv|K-UN{}%&zGoP86z+o;s?Ah3jD))pNP>e1k576@(uUL=%_$T!crLO||5H3~*6APN9aK#Xht@6i4gyDsaEv~Y`i-<8v1KA3ImF;=(W*XVu_ThyH3(c&$AD;MwGgU?DB^Ky0hQ>1F!LR-zNx@m&%bRU2Cm}KmtS80s25aY+P$EFY2O@7HvM?23ef($fdTE-$5uqU`jz6@<zEY)-Lv4?Gd~AJwC5h=(CpKmiDl<sf@H^kb2xVXs|aG3zcUE-<j)kqF8@{|*o)5x$FLWl4F+TP))L0PMimVi%|67+ZE*Jd6FZW<_{@f5&p#={u-l#%5$xID10&ZfN|dA4?awPv>zQZekahFXy`k3A-&W+h`eoqO)gJ}Wdgf;ZYQ3|+h*{74v?A7x-{p|?^hp7-p7~istY?200PE`S99-S_QG!@E9+-IbP}<ON^$c2F{>b3flRx{w)eFxDf~%LlUOifUkfH-()iZC(fa<oVHkf+;i3Oyd`P~npjwclW^+6HpmWO5FblcND$n=VrrMPtK<H1qsgO&Sr;nIISeHk_yeVDZm364I5O79hdK1k`|A<*xyE-L`N@W_fmA0HHgo_$mTK+ilW0MIi(2Z5jWD`5ej=N=4-J})njN1vO&irDk)Z#($hd|(Hk7oV*Hd0ttj0(owIUX3{~f7cgmUirElY;J%4kbve7q0u2g&eyoYzF2e1n<3%M*R;mI@bb#n)zI?tcXmv96{5ThPoDjq1C{e%Hb}YrxF10IYQM7J$#V}@2`3+@<SOvv0~Wj&-1s16v$*l}ZxcGM|H=W!)t>_a$NLtkz>f3pd&7$lQn-K{&-^Un#<RaInDN|$62Q3Sp#?Oadr$%ww>&K3#k0SQIPvW7B1Sy>yAmT_`pOOvFFq?lhg%+&fx~T2%dp|Lr&efq;ZZ3p-1<0+3s3(p!-CtMRsg|EUf6Kp`6qT1c=1^g1D^ez1A!Yq%Fy4or$z90_O})IU3ip*e5Zfsklx0RJkHzvRfKn&KP|BC+yg77yYMIv>NbB_kleWkB}i_|!xAXB<zWe$+jvlba%X<pf!xJsWe9HDQww-I_n-o|UGl<?-7Y>WgKpcN7SY?;-zCWH!m|p@cF7AnX1n;T9JOtKUV+^%c~OSpwmmIHZd)H0!Q0v2)wu2QcNYA1?tvA*U3k<7y<PFLFLb-|bszY4#miFsw)Js2c-#KG9KdaVzV-m_wXJWM;O*g5ymsL2wW((au<bRja43-NHLr5*0o!X^-;luCL#T9EXzgLtIy|`caOxc*XnRN%4->gPteS@n-5zG`8T@wgrvc(l?0;=_Ydbr2PExNV3+Fa}WuV;2p9z@zPjZ)20_0Y|5)`-BSuKJ)^D__NHh*QY+xpKk+_vqhf!9`lSm4^Z2M-^sjsNyTX?rG0JF%4SAEtf3HQXCkd-dNuNR0M_YH96&*lSbIuNH>=tL)ZVK(6n%hWiI!-{1E`M_doJ`u>>f>i4U}TCbvT1;)DM#USA7s`qP+ufF$6tnli>BP+PN@W=wK&OOMZs?A?TJhl0=2&B&bE`X>rKMM%z%+DfvI{SOL;OXJjT|iA|e%i3o`6mUSbmnIfA)WnQ#71X-S0JNHUQ~diOJ0=Wqis(u_~_h&6dEo6R^y^Q3ocsDBs^49^h0dC0DsQ>v|^tNkMhuG^OptmoO@saJLeu)aL&001$=YnX93up`8f<&^IF$9Y#8$}YhOF$^4iq%&;iO1wfTnuNq*2RR^X0HUQ_^%OJ0;Ajcrfu_~PQThlDMD2#pRKTs+L$8AKfS0TIVV5Haps{wZu$p@@IKnzY#ajkMVN>8T|zb{GNHO}^v3r^V)L)*Me=9O(DX2N^IiXXo+C(_{C}@|8y|TYl^<T{o(m39{1%RT;8RtS&?LcKA7-T&J%A#?p{fUI8-ZON;lbtj)PB*?hm`0c2zJs#9gtgQh<bm0^s{dWM-VJA!FJ93(liaIY38%}#P=s|-V2D9xGe2Mq@A%8t_m$eWE#*shT{yXJV<-_V(}`AU`EPcG3z+JWPRs-M7r99$|#mXwt95JDwOrYdoE4Gb-}d5{%Rl{nk$pE!Fos`*rl)9ITw8#m&g;2ZHLnw&PfRh~Axh6}?cunV-BeA)Ynf=L={XI&@Fm+cOcFMAp{hftI8012}*P4!Kf4V+(T&g|!PvnBB3(WcvyrDRK+-IS|aGdZ(gtV)^Pw5H77$~RH?Dra^{%53}&OEYHcq)XN4<I;@TnhZ{>cVeI43M-Rl<M#QM3?!d8`-DAlwi4<4WGPnU&nDT|2rJWPkK-mGsU!g<Z&flQpGLd3iZt4tdrPC8oS9kIzK=B8QrA=_jrQP}<ghu-*N^PSb?dA!oyh?+XxEb0c4YEqzVMn8Xph$1z*YQf&!HVERauflJ4s!H<*v@gtVteib#0>@TcOn+A*3_yRcF#BYPqXUq&?O3a1(1=*f|&=iME#}(MCp0Z}nNU1KudnskD8`rQQ5h=hEKX%-)SB*Lsm7iC*BUeRVU|Q=~CzY|xp=F|E`mMl1J6#%ir6eHyKC#>1w{nOzfQ+Ab#B7D9z1LkBG<*|XKixG$<gFBuUHvja0Bt&t3#%#;o@VK!4K>7kw!a}Ky_Dp^Ou>>~NcHt*Usx@mOep25j&nC1Eo;Y^b3Bw64COOzcNiL%>nESa*2GHgiQGgz4g!`kM{Cd&82D{l=7<!ni_SD!O`wJEd1dr6rsT5sT#*%cYH!@e1_HKqDx&2Af)ajyotJf>dfQf4<-kutlcQf7OrO_`l0V^CR#y=G!g51KZc{pKen!OV*=CECsEwArNJ8@O^i%}ev*uOVZ$&-qE%gNtQ>Q~#Q>>eJy-bxstv;Q7$YLZWOhtG`BumMOdGndHl6&4z|xAJM77yQ|~MJS5WYoi>KVf8kEP!IEV2q*6UEcD>0VrpH#?lcdKc7YavuT{Rw9QCVAt*ND!C9Ss0h9&O_oxZY*rN;Ja`kOP}72)TIO8)63R-dUu;#{Jct@gtiCyJ<^<o!I64#Eo(8;pKaVFSD!UDrtZ#3NhR?s%HOiq$(pe6HaOn#Kho8=5Zq#wpoc9YGEc;nGZXRhLH$cTxKH^c7~Ml=|~RJymdSM+P*c9X+}Eiv8}y#cic}p>~T+Q>E3x5(?(uwU+t{sG0odK3hGR%=;O$Jq`}q^F%B)t2P369ush{BuurIqh&diOQJw}nDMtdj>qYH;nXt+0Q<>GxFKk({(;n0Y%8G5&Y<yu!kDcu@iAh^_?6%I1O{FFfg}0~2ZZyf4&J^mOBby4h%_P}1C4tIt(7X6HbT7<)S)D3dTrPK@RM}E?x?ig7O<p|h240QWnBz-+8qTp`qVuKWG$2%-GFt>*lKHWj21rUWXLCvoQs!h8#ie*@BYmze>#VD*Ykw=D)1yIcN@bc+Um~0-xlYuMM@2Gi4}hV{WZH%CW`|=<tnJzpYv+g(R;AY776y|@!mSIMb6=WYJITUl$60Up4%C{iu91Asc9#<a6;f<-k{Y%96PBjfPTpmq*SS%u41rb@wkQJJkzNlY8xnhmKh2h%9=unA#x~}Y%o%U8>shmGH&nj?6p3x9Y_spR>LlALceWzAQQ8X6-tD%qftUt4)A9w7Hvc7oxH?YbG3dLPbDO<v7B?<U7BjjHuWhUk37Z*tP|7lI!`6>=-tBZ7sWkOA4$`S?i+%HMbJ=DRo3=r>^C5Jyj3*^scHi9Fq4uTh`L_+VqDz)Rxk*#$4W_0;PJ=I>xq&a*s1(;t&GN<7$#xmfQL}$OZmpnfAM~ZW?V|x^AoH0W?!8&dV?7`*=crcX>}~~YflIi%GHZ9_NrF>%Es}OiSi9CYXE*GE*5FyY^=>r$ZrRC3ekDb`KDck<r|?D4%~d&b10{s_o7!Zc?A=D1CM8{YB~>KwmhH*|2#>oYf0}(Vct7n%VN*D(&FtZ+T#Th@yk{hhcT1=7J~6a3-e%TmRH1cPCNpZFQg`p?)ZM<3yL-r~yOXt&DlDCzyVfCLq7rxqDsu?E^$;%gCnU@BewDO4=0r`tyQaYJ(I#*2WT+>(go#!pV$~MFgUZrvWC_!Wxs$xynn+5OQyCgF=l@7599m9pwa=|~zMMa7%5j!dvLDH}U9Lbj>KrI)MXMp?;4Y-#27QzVrBWF0Pqc@84dG^P-V6iBok&F4&Wpkc^6x|LoQ}kCrTeq-vf-h%cgogr9qkqbZsJ*R(%}c3NLx#9qh2k%RoXs%Dj><0jVblHs)v#{8~L4S^{K@u6oM3m3`_OMkiphFQyD<@gTW!B&>^wJBr$fXOjwT6GHtkW2<ibR#;!@6ixXo<Ix#lOGG8U!qz<hoGDtdXmuAQhO(VdX5L^8jW)RhErkj9jm0+ugsdi&qitLF<S(@ny#OgHJQ*JGrCOds#q{*IWddAZX%v!&6NM;fPS<u#F9N)gTblF``@@4z#Fjz&tY!d%%FO%$3hYHe++3EmVNy=<ZJUJV=21x9kU6r`YjQIvEO6fxgiFMNuAaV>B-bLM`5!Ttb$)?VhFmNt;_D-y5T2*pFpdyEMbFFe{Z-a6-V!y>q+8l3kgJcU~ZQ$A4lH|k5XK@m~Cl^@d(|$PU?8LRL(Q3D*(ANH3nn7El`bOuCGk%;<k(=VPi@fKtme}mn74MfMdz77YmyOAZE>td#|M_Go%HsM}C(8EXNgf%SF|0p4BR#g69h=;NsW6`sn>TYLx<dNGeUX1-%ao?4ON`B1pj`LbAg?z!RX+;Zt`(=#_k7SvoyAy7%=I>v*3js5Y^1n``Zdp}JV3ZLAB~sf*88=tb)QV?l~YsNM3xU>OL%7WgX5|thjoOb-EvmoezRDYY^9nxtmA5Q^_X3)tqNu>bE|ihvDk;1#M)JkgYr{^h2$8UN?@Jc0Ix`3&EDDo8LT;0I$-*0GT<hvlUGlLFIsa~OKh8+w1}(~Hi+!0tFc}rz*3sJI;curEk^LKCU-T7Cha;mcs;88)t)*G=hbx^t~yi#!K-W*YQvJgI?xeriHh{eUoG+4<lL$~fi=e^v$6AH3hUA$h20^0vD|KnS!93|)(Sf@coJ*o6GT0M{}>>VwQ3-HK+y);9+R}ZGKVoo9WrUHH-<P=!{7e@Jgv1amKz7g_bbt)11%W2oF0mWS}O3!?A#_tdBQc%;F4jLJG#5y5so77#bEJ(K>)l#&6%xn{J@sj+T6x*r9*ar_ZHH+vM*39SIlm0D`jT5rhi?vJ8Ugm$Z=g+Hk;_$l|0uuuF7G-jlG?GktEY~*J~<)U2Jp>apBwasjEzv9ga<qI$$Mk=Dn_ASvi3k0CusO2(pHO7|AuYtR7IZ>&;Cg+cg+H({CM`5RpsWR-#(lx5U}?%=Vd1eXSd$N0TP!$@goBAK&Jx)Ym>|zE0=b>G+7Gf~4j7ui3bAWesIgVB;iZ!s8DgUcN2mtNo5TkVuUMX$EW&LZK;y!i*4VN)~LfZ0U!D4U}ARSuW|5SKNjD9^(d0Iy@w(xiNUof2|T=V|oJv)kbU|bRj!93HB~(Eq03o1u7+(c_R&WGw+xZ56JjcI&AV|dslH9)0KqS?%?UL^OC`)!B_QpL7%U-@iOh6O_q&afQ;xi<nhDFm`z+>Q=nHJ0Cx3ip!MaF2%2=|0Hp5gh_kaxoCJ~W)!{x^8RjV`$}x-zsMSs7J#>saJb07pnH1V0lDo+USkjc2`zlPu?s}krQ(-OP0Ygd(^xf}NL*M;Q0s6j`d=%g1vuvf%_dg7tKs$`Fo_$Obc8cf?`G#ficf>at+13~R?%BcbIKht%%U0XXr_m-?g8Jefpbq;b2>2%CwS;(^em<dglMUA-qqh81(DyF6Ubdv#epyy+KMQ*&i`0jPCC+mNv6*JqriQrk0rG2mcJw=yB!=+^0KUtOs5a!gs$)2ycXC+c8XQEQ@#H?qucjd0_4f>VkG#nc=btf3?o12`J#?&lp?4bWF1=J>cSN`*C;e`Kt#WCK42Up;cSp?C5#)qyHk2gR-sR&5IMri&wiN14YhNMV!z!fvWCrP84Rv<~>FzVqJ#4#NsSWCWfN12lWb<HPq&rb4fuCa&0q#EzyY>aTGtzysNpn8oHV^m%Al<V~RY2YU*bO_d&MKhp<J@Qo&V85H;Z56;EZgAGY1wp1!0zMWbVOq!d1S%6k2V@i{f=LRyN|PI<Db2+>}YoyOEuiRJqX<0FG0IAB|_5caoi8<&QSMGXid2tvV1K7-8;Nz3Rkf-?RM`g$Fl(4Llfvu?q+C$+%+`}g!|UuZ;Wv718^VrWEFx>1>x=u265LPCg*~jb>h8+_Xcy<_2CQo#9IZ@eQPl7H=&>%Pk`>IO3rb6eUR>60(AFz&Wb?y9Ug3L;M~XM;9sW%=Z@a<!zr%{<?auHaObC<eoR!YLb(U7Y|8l(5pBXLCJPNA!>|(S&N|g?uNLcGbEg&5T?>|Kth>w0S?zG~OY9Y`8t=|_R`ao>zX6fyF)!wg0pXrsA>e%*8(cXGWKi$5S}2_hpCSiAH%-QKmwHt6dAy`o2~7|gH?Z$Q3)aIzoXAtqcTmnBc|hs9y(jhP&=sk#I6fcvcamdiz1+)CsuxRoNbq-Za+p*}KlSwJ+3*$o-JOnT@+>nk_RQ8ljo%;mouLW7L;k%9eQ!Td=(}%1-vLwY_*~(iCV^DSRp<>4eIJ9I7${4(Hwf~bHD@>w@I6z^f_v|Hs|LQOp9~fGt`*^+*!PZi|KRr^tj4~NP5IrJ4`yl!eoy%KEd0Ism`_?etjycpjU})FzeC8PdoUmZ-oPsh{yjCZ2T0`YGyWZxwg!mfPk7*l(OZUse;OVfEv@uB@~0BZ?xBI<p@wR{N4ksjCsTvhdjSeBJthgMfFFX1XL+4~;=39X-%MCzD1dk-WzAPrk()}^IU7<ny&+Nqhq6VG1HZGaGDzxfKb=&^oq$2u86phcU?DY{u)wOkH6x?L0clo?Zn|)uFfE@!aPd5-^jH-d$S`shIvxhLK<RxlHbU@q6*yjcR)US!FH4~D9>5EXj2AFd9vjbYqXio8i5cXr2{7JIb~V5l?3Ats6JK{bGF7hnSiHA;fW#l*8A~eBre2=@gQxgTYKqe)I%|iCCu5Wc&-`o9&<=<n-#xm0=jg_*1wj1n%{yM$`rMAqwmjd@tt!oTn84v<9b2%%;j<A`A`b^9-Ft?`Ggvvr#e=CTfbkwCnvwCI6&ml#MrAoBUKMEb9&`m9o*PO~>q&777GBjz8lwsXpRG?7F5=%+W!NUQA>YSof@J>^=h;FF?450aFnL`GcqhfsCJmZE-9@65A>BtwwRHfRkf@ISvJ~oW#4b6|BN@s|u<l0TBvMiec4v>ItN2d~=>)B6hrC<ANgR|uz;}F;qNj|2Ngnx5<PrZ>1wdqfq6GQg<>LW?Cp(m$g1yt{m9Y11ZZtW?+@!w*?tPcbyDniB=$$_4k9p4xHR)Xi;$2T|0rIY?QH^)+25LO@$1-?#&jxr8Cw$$cUxIZfedsk^bsg>oT+U#DxwA9rmSfyY0q)5RH{2S%>uBOwGL1`UVbbSK+ycUV8xZbIKN+rH32-O!w0&=K$}6DT#~W@lR%;R)8D1H@UH81EgJxv__i>GH=ZWR=rP;^RJ6?<kr~aY{aPQzRHuga}vZ_NX!d*iwNLGd===O9OaEMHs)uq_>ak1XnWAGDU;oFey<8AsE{$E?~7?c9rlcH6q_H3w}?1@?>rd`BBBkvViaqUW7P~lQIyAljeB%X>Jczs~(Tl}!5P74KL*6_7s*m)LM;n+&|Bd_h7euU0^V+XJANW`j)#LE-29J~(5P9niQ3v_)m<R&e)PAIodt_^Ix8D^Gd8FU>U&?=zo>_tsT382<Z%Jo666H^e!k~gYB>j;9I3Skh?I&MzVZ$m?BRs+}F3~n8MbEgWouKr?kzvjYe5@Csk+zR;mXcoQh4h_6+=v3bcdBcwwlVuhh0RG(Z1XcilogwSqP!a3nsfnU%CC=bYnN%kUf|2*D{1mZH9V89OP`CiQ@@oxN?_|gocNI=uZG3gqx9GOANISzps*jsG9<!w3>M`rwj;8^h#A-%82~CCqQ&)RffTySYBimV+7U~TkGSgl8lITXhMBDES3!kpP&LPy{;E)23CVbq&ue5_JUqgb$?8pocpPp{Nnb7otQstWcOq5B-w1x;(SNp#VqA(<E>ItAXzOX)vT~)=D_W*F})Ul*u&lK2f&FU|xZ+tO<#;JP`5~wbRjL`>J1+of-*W_+SoB>D`hc{%Lx-5Ud_+vFsu7atveXr+ItyUk=E>G9sJ!qIZpL!FN`UXa+Co&9d)@XEb8n_d#C(?31-4^55O@|hh`*xhVZ^G2Y;x=&Vf9xU_E$3D8K7kFVo}kqAK|wPExQ{<ml=^58bOrvcLF#_n<JJ?5x{pJK9f70dA?nFHIT~7qPq)L<@rR0YB$4SnL_M6wCIKh(DZ!_=Be7k0lfVdB`xbC|2{s)8%}j7^4dCfy4+Eqo{$&QC9>~{-Hmw6U;~1;#BLzeR6PZp6gQKw>3o;$d)Tw}_o5!Zs0GjTlHTdPg^bm1v6~SL4Z2Duaa+LCjUB4;CA09Ma`KL8*khd(dxb&t%bx;>mY`TQk)6T2oc!)tzE55OPvX-cH?Mh2^g}xe?boR34<VcrTH6qzY<5$7UUo|8>=4~CEHK4U64s5!gj6JXfm5%vnCUKAyn%=}ifu{S6OxJS~$|h#0(CNMcs_Cu2`^TqmbBzuqowi`qAM47Ii6H>gJ4TDWQ%e6zEUw=5jH4tE2cgcq4U6hYXWAwIO?b3e8T#9N3^%gteapV^bn}E)<agtmpKe&K7M#u-nK(3^2*Ls~eG+=v?~6<?YP413(mS5s)y46jq2bciRusGjeYOhR&}d+~B2RY5OkaU)L!Xp-DL7qD78(H%J2rhg2Rf5gU4l)ov7hBKHr+2k)9H^%Y7KU1NPoCiXnK=<MSkqraOwENXNOin4RWA#KFejsS_`0bHhBe;u57<7Bwe48HqKxU8JE7bsZV&4dz66EQ=OKg(v3qNAvdB<3-a}JQK~q>6x~3Dr*XCe8=GDUI9*5G8JwP+G_``$IqsMVeCMF)yAa;DmniJvSW6Xv=}C!xxO5DGx9JCjrAzq%G3h7_Y**6&Vj3`X`HN}jlfjF0S{V>J>6#(}-RqM<yz}b<pa%$4bU3!{i3H+^01s9U?ZA`NU;!UY%h?{Ati{QWp&me7b97%F9UXD3XKKA7N5hzpu?wuB=)|ZND0;f*0^Z@yg?21@60Wxuw1Clzg-k5E8n%BR;p}|r6pc>CPdCv1ioIwajLzdRI4ciCmkpVEv4qB<Z}B7F+SVFl&{133Qy4eY8V>U(;B&F_h$Dhrr-65_@i8{UQvaq`RI+J4d>Hyx6NZjNF-h;m9uj41h-HmH$E}Wfqe}$@ID8hGX05?*X%#~Rq3gM(8tnk|j{B6xsU;S19)F(U>xU0P-yxjhCD`*&Z<kgJAp9?kLg|6WBIut7KTbme^+YDYi*vT-d*Sd&a+4VT!-1i1)r*BV->=ntJ|KfQ3$bCqyQ~~@3~3<;2fPdk$_MOtnhy*tde$9vLfs*RRRw%LF#0^J7_CZr;7<p{oaeqPsO}uboc#x1OJqZgJ{*Mk^t8_?&ZeigZW4ewpW=mwP5p%t4d+{Rcf{El#=Isl#ev6L(HVYtN@rj$@`Imn|IqQ}+t6}`<O#xDiCc&(Ht`dE(JXuunnHCwb}V@Z%((N;VhRY-yb)C+%^OhxY5p{+uikgAA6G%m|6>(U^DfAS)C}^pQv{iJ8D#DqAkQ-oGxw}8b9<8Yki=z2C1T=%X0hhI)AYZ|raM`YYhCU%Av3LaO0rxSVDrrZi4Gt7(a5)+eW-J;cVi3g{BM#DBZEBeomMxcsh0-&e9Wa;+t3a>X4dtjx!&n`K=e66cHL;gv*FJ@`u{Qjy8fs#^}4P^9`Yw^2|?e~JKb)Qsc^tSP3_R140@+=IY>8hics{fTs5Lf*L2rv{)Rf%PIveT*bDs)l4fXv56~0pxcg$r2-|EM3XM)o+>v5XLXZ??$=8Vk)Gw#rC4mbx`J`6{N)L&%d#CZRtL`-{N2PlVN{86@`NT~LDxKC7{fP{$oPmAHt4hIsfUBD(zFl1k_8>`&PODqxU<WeYt3sxaskj0&O1l}hCI(BwZZ=k(h286ug?(JNTY^pp9@{U=!cHQSmTcS0Bw}w(guNd+Ouig4eXMtZMvJqA_@gWtyMm{mw!+hiwt`N#gVUeuPBXI4t461n<zm;wApY3r%YAfZ_;g9d&b=(c(?ufZ;pve2`)FV!yVc=OJ3{?5L}5e5m>|??ttR;NO^EQvCPICah>a{peax+ku&++RPV;A`VD|>i!H(|=@br64!j8()J#@jQJF1-1KMy<Jv{{8Hc>18|^!|C+$6Op6;i5P%?FUM$+W_jZLZ~YpSqf2)2ZgBn2}a$oPQ;GmS^COOKTXBnsDh`96%y(tGblctQ=oPCaflsN^v9=rS!nuX;H?Il&L~1`YNR~{TKF-~fIa=nFzISLP>;Gs%EZ%Xbetg}*QZX54qpN*k1FjV1k%BDH(4Lh`c8Vn1UQhUUgs68p-51`(h1Orn1H(_q>3LH6x|Vwx2j6@p9e(Jtc`28jFG1GN;kQBGI*899~Ks!$)@_LXGZ4YDRhr3j<M1B^yXdLdxyzwL3SOofbRo;4q@Nwo$9C@SjI=srOf;Q)32-S>!h~Hf0X>|-8fTS@APVtuaB`LSUU)Mq8^<AVCa^jMJPH+sMSKzjZanqMR)EY2|Ki20f_F{k?7Q`N+5b)9J(e~B@|sui~9qjdznP+BCCUGahOY>=-d1_mM|{yrkrJ56%gHk43q9<`>bgi)r00@$HOPnBclK?rY3F~5`A|>rkA9+Q*X%4QTE$I#G#*#aej7^4Fj_7#MP9QuRCatHAWer&_xI7s=I8>sG9+Y2}0kkKG3znhT^R2uu4T&a+j&=yem&HYKb%HG`xt6@d1G7kqku5Do5>T7~Zg;=oubjC^~pE&#P|g7AxaQX~uN%B-Qo@qRWsX6N+BXjJkiS_HaLsTn@z1zkM^cdzG2my{HO~j&rS8{{=8Q+(Zc<+3@HpRXhEAe~@&9LNG7jFb$}FERD^r4wv5UXptw`!B>w=rvg*Jjk7#7YAJrT+EneTo;Ya%R_U4{(_<jh+Z~R25yxmsR_AIT-DrcR@80^{4hu5<kAK=c7&LvmL`6C84c;gsq9hra0f$%Z81*#riW`M>0P`L}>dZZy0gwZf)!EyhA(;T}TnSQVOA^DX0;;P*UD6~$qsaoM46v>nRRHtiS61A5(m*Y2IuU}xz0)<n48(42Lw^*<x+NQ?-E7E$YVRG!?6Lr*GQf)1^SK9&h&`^POa;1qOhgU}x22S)G44&T3gR9BACi7l3U4=pp^^&Pufn$*r3b>d6L)uAiL|E2G>8Q!B$uug-(L336ir-TfV(rr`FO+LkNqL;-~tf5mPAy_LGC(Zno&3bx}WX~beERWZ&ReZ9q5k0JmPNLyQuelC+S+*unXhJqulx5%oJyE?xRTL*Xh<J_zU91m8spkJfz1M*3$>+?!{@dWr^Ks(s1%X)ffx55Td()dEYO)KG}X|fbTL=^R*TJu4kXYMnYf<_`S>95y<FALeqwS?;Y-7UrZCByRQWQZcZtY+LGR#<d4ge9z`M|hZ=tw3LXQfC1JTT6nyV+ZAwl|>NyZzQDZC5_YUNx5l_v1WKa68GHW9*kl!pq;<vyUX90=>dyNW6yjn0Eo9l~-A5%^QyDzCTVZ+4t4!2zh`L0ep&R$?CF5WDjRBFY>=K}Rk+`AT)W8)KP(#gAOCGdEyXk+=J8YIse4VyBwoFEe1ZWT`ce|cSO%xP~NVM4<!w?O5!0=1SLgyQxu2cdrMOFLv<$Ha|Md3hRFqvo|JRSU2z<vT+AE-|~eR@iyJnO)Fj*m=)D&U^ik^E=6@72rJl=HHm~>jRu02S`BN2a(Fy5jS<rVA<Zyoq8p0IkH*?n@@K~Q{cQ1xesoht%SDQMxP;KV{WDtG|zt#DSM}N0cs^+Q)vj$`K~(fku^{ZO{Xg5KShcKisUp)yhp=m`r+n(H#V0tm3rBX@ZEjt_+sqzPAfP)tW<2@K(xgI9$(w^?><B73j~ZgD1?O5vJsKwe@Bi);&tB}Ui$Zr2$p6T!+MFK`Dld7<=n?iXw*UT_qQ&QX=s>w-gHa0+S1hT!c*O3Gp?g^9Qk}&K~+U7?m>a;aiXH#<y|OO+%}r2edriGB6>-V6t<lMsmdD~z8=C+0$hTxS7E%gjx^q9#?5q;ZrI>@)^|z@w|d`WtXxyfAbVb>i4v04$8s8M|8SDQ!@}h)z@#)0ZNI1HR$=VpVT0^Fqe2AJd|8e%(ORLz!gIOaQia1$2p_{R<ElwF1|W@?Y5M?Npk8)TWgxmh!|ag`{{I|%kU)E>XA;2?LE1C-@gf1(-tihlyWZ*bOy@3hd?Xtc!lyWM>XoE}&t`)cBi_K-i<Ml=2Jcz3!E>-fpOQ2Y_W0AwA?!10;Nh*%63Zll@0|vo+lPf^%>|!%&#9QYo&{|W@4%DI=BeH(K9X6)+)L~wjlkzH_lUg16`N$|sT6qsTz49o;o+$fi$Y-3)rkZXct5U>#+5+tg^Fp^aV-+VBbFWU5Nx>n8X~mLI&f(3yROFFXEMUmD&T-Jn{x*4o~&nDKn)2CrMP=9i@Q&(-L-(-$7U5p+<jez?qz#OZ&s{XTKFmDc_rV~ldS^xp`-7$2h8|;wMAD<3{T!)HZi;$B;n4>N(ea|Tkq1!IxsBwed4W$b>{Vor0}TcfMnhdIPqTS*L9fq*NwkdbI<^uhs{D0eGg#|N2{r@_q-9Wk@vmBc!W`^$sq$_eRfu4;}(<E#kDZ}R1KQd?3&{6(YXQ&KjD3qD<0=Y)*gnBv$JWQ_zoQJnmXlFhc%HoQS*S2_?`#^C|mf~A(sD>R3p*@PBPQVja9r(AEU3SuO7P3+wb?1Gafw9CGFzeN3QsAKdm?GR<4mLzE7g~O*s|ktQLw-(<(dK-f&aI^LCrLfzF(xPM$?lhv`_5YVle?)mG(+Z)9UC<zW0qvdT;I#4FLDJlFypzjwICf#6sqNtge&WAZst&cmfPPuYR_oG@Mj;0lJ3PZy7+o{B0PG+zv5#^y^M#dPr=b<;PFpAH$Czs=Jgcf$n+!G&v>rV$SPq=^HWLoXye>)N(auV_89Q>R;O%aIp}mk)r^SFzIMtZgYkKQ^QAd3?Uwd$1KL>^l{U<o03G0{y}Hrya?=GcY=zB}ohS5p?^b^G_SQh-K(}*`SHK6C@%{bbb_q_Zb<rN`$^7iT8d57=6!-^J9mYql+w^B<hijTpeH1Ihqlmq~1J_ZyUa-dibUc)>qQ3cY4IhpELG4R;G?|)YuQI^Tj8-KwasR9iX4xBFGig0DT;H=&B<K*%B!_pC~=;Vp;0#`&`Ksncq8%W6`C>3Mt~fEJx*0`N>vLzJx~QZzO5al*O29Y%O8=UV7lmU;|h@fLjVOpQ=wyK#)9;&XXLY2K-nIMpzwx(~HRu8hQ(6_|W`q`gl#s<;eh)fusOpiCiA-awI}nx^5ovQ1FqgH}cPeA4@z*?`I_veyuV3Qiq;%_Q_)g=7YQ`N}o@u%K;+Kc`8Nm$>LcrM}4|_jtmz66=aGx*o@s}o;#Kebz?KPuO#Z~&d8xs#sEt!AtRW~u83I5(Bolcj8BQcQ-zTxbFC?nAn|Y|Xc*M;B(MybV~TwGPkU?32J2aJXPsEEhU}wA2L}V|n|ji&v<LjQpuY$FuAs^b8R0w02r~lsp`i7#GarTUn3ee(C+CLwoHO#a*L(rYNKZ$|v@_=(_hCjI-Un=Z<V(=7;_gI@4TXqS{<M`HT;iouvMojK1>$)R2)J)jKLgxXS>ZFPr0@keG9zl&GekL+)oEBjOGp9j;|N(5XrFUvWI_9zyl#g+sDkYO=fIHtO}-ZsId|g0o{qzt$8o23y>q||3gG?TXA{_UMsI^0cHau!4~o$JKSSccsN58FYkM-N{pZ67+B~oU_P29J_(_57=kmh0JzUTn1x9Xo<B`DhM<p*t9;Pp3wB?7FHwHw1C-GKrVA5;!PWHYu^TTiPV%1z{FqA$<|NBiFp5-?tN`JgI<$FY7Z&JejHmE*5^F7Pw8KnL$u7MxvVrvG|-`NfJVABx?_#$+~7}){eBhGLT^Q1Q525~>YRDpwCV%$jR1w)7Ct3ImkP$f(S>hm6aNskV6Th23naG=}hU7wU9NEYukxxf><yxLSJ=D)e<=AhHSW>#Q_=kM@32i$I>*}D{XNtWAD`FOSgSQdA(9(#V>vtsi3$)3s#@$z)9=Mx(`&+_9v79jq!-8S`kLVgYo!|z=RI-m#&0qj=qMztv{c;bklUIoNw;eZ!=7?Ix>gP(1w0)oHY#Yii&!%N$}lM)cJf$)jnraF^2iXYj5_<!PsPBX~`5-k4KfJTlxzM>)+e+MmA^K}l3&k}CJjrMqcr-;O7@;>2gq{R~0k@&q28jV00stCj%ooE4P2CKRRiBCUAoMcigID8UZWO$wI96&@Zd7cI1Z-Tg?C6mYEk9KKJg1s_v1rYu-;Z!qnY2iTB=@DuiK8g7t1>!$9!7mdSKBghag78Oa<g^}X`N~dJA2|LWyEKorsetBsFdRO=-s3jaN4mtl;qcR<*c96^uIn5yP5d*x>&+(1e2|W2$Zd6KO6!p~C7fV~;y=qzeOm8ui45&q1mkb<a3rilkDld|Q@-e}0v2EEM-o6Rw5?!#^@NspSEkJl#eX4v`UlcneEX<ZhQ!}Y{EBtusB(c@7fo(Q;U@-#UM>TH@WG*;ddxNS%MmY+TVWlja(?Wu3WA^XZo>0h{BDEVpa>fc_6(Xr!Cw;!f0L(ykuq>EI^cCDI}R%Y=Xs*-p5CR1Wc5>Q45&R3Pqbx+O#oWoBvqlobbn|`bUOzecMsXLPLo&kdh&#^c`S%_rUx;&Khb%BiQtXVIAj&*TJvMtL}VjPf0F2DfbhA?lPpika_$Tbgim6y%a!u04Q8K7yy!}!y7Sz|%{!beo5#nVp=!tJZ)pXK{gHdd;%{`PFz=WtqkO{I4+MqJ+C=Jtxl9D{0<LgV?|M8?eO44c<iXm3@I^cJ$KMB;LOJ9;#L}v8_vQx!qVAcRt47_YYOQ|)cowdusC${sKCt`1EMi04tJPpE&DEjqjfX6qf$YsVEL9oc`9VO&B_2*v^Bs}nRe<}%DkJN05=%#)r6K`BU6_n;t6?xe`gd5`f$<J{Fl)$`A?`;f8qIDTlh4B2x_&FM(;f=me%!6?(S2c;gOvw&Db~x}7-vX=NCryv*I*in0un}emfGk>LxI@8plV^m2s9+A!&`>jWrnj)H7A&>AtqTRG;shk@LCT1#A<v!pFCscGiH$)k*e`MNR{Ei>~qXRE+%<?UNbNk#S_YCfmh60PYpRxL+b;q$BRIA)u_9TOmn^Kv?ypEBmz{0t{*i|oNQn>tIdHwM~GJd*t056G+?HHVC)SONEgV%?6+_Wk@GBhL~$NxzhN`SvN9NZ{sANBo?-PYCTQj(*iRj1uZ?b(9jlUWY>4_mLTzA>)PWitO+Shuctwg+p%ez65N%K}y|s$Y{UYg2r<em&DZ!?R4b@lJiUJ|n5;6hxn|A$a?AeW@yE1Tk{PidLD+8u~7Jrg)H5iy)2LhDCfdDJ16=^<)pI0$Z2o4=od}OuI`K^J|;3y#%kU*i+ZB2S`*F9-B2b~v3bE<b~%7&Y#-+s&@4&)WJl84Q2#J-fROb*MwOJmsi1KnZ)BrjmjAX}jo9G_IEKG9X?(eTfZgP*M~4~E}`!@%9fURrJ9Yv+ORDA15CqYC`Hdc{spfLAOr%7E|cSwv5yQ7h*C&wj9n#%abF?QnM;%OK@s7Ph0^<);eIy4`r9sl}%S=B^5d6Zx_w=yrJwT+S3NK>8{Z#xSw%I4=dDlh-Iu*)C-cxMZcT+r;KTC4yawPq5&mccU~yK2uc$u8$+MNz0K#VNue9{Ai@Y%n<T$b(y2~lrTsJsxA=}JwiJ~J)Joz-PF;{JU(68!Irm3@**~U3vR;S%eAy%sYriKP`We$%SyVGL8Hq{J&-ICU7f&7#*)LIzrdfun*39%;b!?%!_U)!Zbq0Vu%pkP=6HxXD;endF3+Fh`H0=l0UP2RJ<*-CqRfSi8&GaC>RpmO9V@Ur?Qphm0Z=Xv!aevM6tU#nand2$K!b=nd)01{1x&7tSdK6$7B0n+ZwH)aI&Uc3VC3+_;tmmWPi0zlsVFID1CDcCIcD7itIY^7+o9v5vTU;shXpjgEzBzrD_~rS`-sn1M*Ol0E6z_yL>rc7-1fa@2~ylBhVw&OnUq1rjpBPV1TIC08(&OhX>EswOaGI{k*}702^?HK-h+J7?4vxZ;jw`Q7QV%UI3p1$52`WY$-52D6>nbEm~gC+JxP4mf(B0?N&o11yFVbD_g*_;yFpL0{%v1CIO)}?h@CN!YwYIi(qyc}gNv|(Vaj&DB<U@Ofp76hSm6yYEncu8-J2^zfp75|5OY+1Cu6|b!Qsu3G6=ZwTs<8I_?s07DWGn{pVa!u30!t@Th8-H_{(;8fT&xbXu93QLc?uOms)Is4;A+PY?JfCC89aybDnFmP{`g5C)q(A?_fOKNmBQGLZr#kbuGc(yqmU{2d>tWtX1}NV>f6Z8UQnorn}`Jl1m2aP;lPQ%kt=WPIh~S39|=u3)0Uwh@u@5z#H3#Muo()*vk=C(%U;cFB9IB+vOn1^WEkihNhFr77PX5y+>EY0?0VN0Q&Gu5k1vyGUywNsDO`?4hz&h&fCTeR-D2=hQLFoJXY&zyh&)*R>7i{DH4Z=?^dEzoiatY8nO>GskBI-#HvJc6eR;CK86YH9`|`8zP1O_O3P_=Nm3x2Ipa8S5o}<(y+9sb!;L0%9mCC_PTtBM*akjsTlh079>;&S$U!25=K@Fc3POFolaspVQsvWTUx$bE7O5&C!JK03siOw12F4Vod&4%-SPuZ)y(RK#8DPzBfQFI9n<Bndf9WXz4rJPPdtah%k8ifco+D1T^ZctZ?eaBW7IEHQCY`!rS7(jdEYdr%`?E-Ib+nET?`3e_<LwA(Us9m=uHN<9o=Nz9{$z^w{xdSfM~JEi2HyLHZiLdj=z}8M`&s_OIgl%rLwl=^>OgM+>pg00OJI$29VXJ->w>t3Lt{sJ%LC$8Sh&4QjYgp8q%hvwdYAN>!Xm`m<vTDVM}@}L0N-tdGD%lX_#Aq10zPCyz6t9d@*bUa<Q0g8&dV1)pl-Td1L-~5jWY;uX_2o;EP;1t&DZ-!c>m?E8!~5svQ@As)*<A8H&x7d`P$&TpMjTTq<+4h4O>&2FKpPtds+_(>HREPig|M>@mF(5??}$OB~5LVT{zyHLj;^7+;Xx}B4Hd{fC0*KF$&fa?Y$kU!JjPcZc@z_fN3|vx+5LgyFP^soXR&h&RYIT0pH_o(le8^bf$R!F>}HO(bFc6g9C`zYyNNDF*7oPnUW|U&i@e`2J7{?0Bi>B(Q}49Dye#J@8p!0`}d9ZmKvHyhf0?L)x<{>%$W9?qQ8v@kNGk7>YO^cY092BK-P~w$?*Wu-!uUL2as*!(yYXe9O!=1S_!&2!2}{t%55MTPt&`XjiP~&-%%rM(()xPFwVW)D*(KFw{g;A`@17wJvRY0?^VOVO-;Be1h{OrI($A*Je9SFfIkhwPm*asW+G84)<=)n)3<IB)5K*vW^6N+0m6+F_SD2Kjr+9#!pB)@p}H1_PHm8Iac#A+UqFLz#7rRsuA}8y6!^3J^MF3&kw<^0@tKX}cv1Zma=s%f;=twS1Q#n}z{Lk*O<{q5Yfm^io;*zG_a;{porS}0kMHaf^*5qI^3EQ8o>a?EKH{97ER{8iE1@}_K+BmYh$>2zr3LaWKXq8Xi1e0P;<i2unL~NY>xe`D7J#?B&g{|T0p3zXZ*7#KyXA=%rd@R;xfI)-E$$04Vml_Y6ycryB%JU98^U`dkzD~(Pj(D!_vWCpw;MHz$ZiAJO_O5*cJpb3hl=Xn)#VG{IM5Nx>8?q`7dB7Ks7Qirb@66CEOGF$mP{M8Ne&3&brM7)88ZUI%yVvxb4_CF(@25;m~bNtnj5rFc3&(w?v0sve-^)ucYCNqtyZ$znZ<6SKr*&WnH05+GIeh%$i3D(V0fMGf8{XRc<E{vHIL3l$BD+C-|&V5&4!3UD>xLSEs)75?0q@nq#a{p{eU52;FZ(Fc=ZUDucwv)F}`WC4Hu4$j%PR$oo7)ObMM$iputF#VZ;%jfN9WaD^!MLnq=v4*AjWX38&<!6_Oy4KKnT3$_Z^8TE+pv4$ejh{Q4<nEw6W;)$A!fWj{kPqj^r~AtSEUf>&S&nG;^XrkKb|3Flck5Iq812a!PzSSq1hE;carx=Yd{B%bI@^-eZB8S1E5*8|60W2VWrg7gehQRpyM0y_ubF#`rwE+Uzj$@CK^XupveVO(K9ap;en;JO<%5`L(}SsU`OpfM{8+w^7S2U%^I1yN5lnr?a?R1xW6L8!S=34o}OYCw{Vttmd6#-}0G`Tg~Brj<{<s;OnCjs87=)J6!8jc}+fJI@Y%&nKj*cZ`|vs8f2T$9<_$dBoF-6NV3|2D6%T!BI#hl{WGzswVK6U141MBSz>u;5Dn_DM{yzdYD5IQ1|3d8nZf%VU$l5w;-%vbgL28FS-SU_40>*U;gYLcfS9k3S<5M42-c}oOyR~=7+_(4;SaoF3!#`&VIKz`{Ux=p~cyEmf!nv`S^tb(0Xy^jm4Rpi!(<SXFgqd@5|*wZy9jwr5j(bym2WDxL%xl4Ry|5S)7|$ocpGTyI%TcW^v}!(y?<(hc0JO*W9h|7iX_6&dpJuY~bs~xvv-JUSFI$vp7qm_-1kLG`^U-ZsM^2b^XXMw?1Dw`%#L*PJRmndvWID#hELMGv8)#*vp?CUOxTh$|tYnaM(*%ZvJxP{iU<t$}0niy?pZ6@@J>+9{$?EU`tcW^M@8^ZdHJ=?_B@>E=|GAso!r}{`BXS%b#T6*G#?Bi?b&e=MKu~Yyj*#uYbSt-cO4&-xur1V6bzw@w?=MHA7?nev=*(&CKz|x$}#2hk2sj;Xh7eQfJSB^s`66P6uaxnLmQU+1@SAe7AJ-hdbZjT7Lh+;>?H4dmk?zoE<h$dxg4@>+0M!p%R{Bm3+_7f8<_$d*{}Tr8mB!GE1+$dUx&=4Mf*KqxgUaZhk_e_;PXP$ED-vi&ZThe&g=PCuNL9NcZC02`+qjaqjPTzWZir?)cKxZ!3`9i?gTrlhfz}4F?~hGggo{7AuH<o}0K;iu7Lj_{QSQD~oeq$kM#~@uj7YPg$Veci(vR&f%Y#0B6AhvsVWPeE)?={jclCNj&`P`k|#`Z`?h2eEFj{|8@Ov1=4$Q7OQ`8?k)Z=bKNY-mDiT$=ctnZIVWG2BEQonD?r~%Kh7_of1j#rwUX+JxNmDuN)X_Sb3Zb_pX9RdFV6jg|M<!d2VXi)O!D^1C$~&6_}$l!EzX<;AD%e1a`I{s5x#ut`(Nh2U7R^zM1zayy*qPy`QUd&G&s|rc<g-(6#VW7N0yF%Lma<!^A)G}krfVJAXg3yzWmw2rIX*4kt>f3Uw-q{(hr}2NV6jCPq1V;boce+Iehpp^M~(z_YP^K<@e9!G2%-nKae>t;KNr=UtPZN1@sXQSR=!i&wg|F^RE+V_%HKs$j<~EPQ~Skfev4K_0%sn-c2T?3K_oq!CCq|Q?w5>eCdnXl}|6ocSPL3E`M-k>8-alL#_@PzI^V&(v|ZsB$fT=zy0gR7bqdsm1DwXgrfC{X3T*fEzTY-MT4(ge1-Jj(pzL;947-}>G+R#=17u!Uo;Ym@Nkxr9}q7tU;W$y3s2NFRkwWpYbz*x`3>sb8!Hz+hMt-EnZzyiy%Zb1a^c*axi6@}KWti@y~r$ip$r<H6ktmHaQBnf?p(ZFiVPQ%M^=xqGAeQ5zs#Q{=A^psyz$e@yO$snznNKj^Ar7X2|Ao<`ZkLf(Ewlb3Oh{S|8D8+Q}XSgP;vZP{&aqE=GfBf)RhmHKb~EjIV0mBUAJ=S?DEl>Ul~%oi~yv47iVuM)eF7&j+nF1!3SqjD+CiuR>)CV^Hhv<^U|Bw5?h1_iB1wBNn@iMnEot9w2^a$+9Z4M&e_YbuRlAy^u`r_2&KO`Lkr@o#hLe^S6THB7hRqs%fGIFg4$NzJ7p4u#-@fn^J9S`-w7cw@VRR;@E>L1GR9#+&6m%gT7Km?bvQSKT;FLLRHyV1j^6#?FyzzBm$XQiU!@88&R}NJC`V1}a&<uTl?$&>VOmg5??YWuj6qS2L&Bev+Cj@w8_gE_@Y6||lEt|<$=)KusG8_CwCCSXNmV4`ld41tSit8>=*(TKLZ25_*tIGUI&?3Sgl4b;g`QB(ESAHeivTPuV27gTz5&fNH8R8~0Md!nxyA;Bq>EZj3ZO+UA?;)_>C(G$RJwGc0+wztToo=oH)XOyQb{%-I{hyBY`0E`5=aY>Y$H!}>B#$cPMsxNtpcH*>&0LGx^js$^P4N5{s8%SjouvQK*O0npmnS92;=YSw@GJ~4qdwY@mu|Y>r0=#bLWkDn&#y<-yypQmY`v8mtoe${3DSgU#*<J@UY<O)Dw21Q$a`qfk?P~_G?HtvVKlqAfmu7&geR0{m%TbbnK&F<_{|WJ=J2+Q<^LpPkhb6>>_vW9tKG<BAUgY&)hxuiD=TL*IrvW`woP-rZ#oM^ov;qAHMtM2jtOY`=9o?9O}OG<ISa8pQ)zw<f9Ah;tvJoE;gOXY?!0Bjw%C-*BQqj5_R?Q(pMK?M<1L~#s)_BrIyzwDbDBx@cQznw{k@21B%z(`XOhZqjO0|$%2`kCGU~+Zy$8LAtO}KQ5@Yvi!<{wMk_uZ!oV1~6(V0OlSj!L^5lDBpgc}qd_@aV{+DZ)#8kUyu>9SFU%^HC@s*`de+C;}dUbK;5Sx6jBqpTgTd^o@!1+vtGiMTaiuiR^0Q!~VH<vy`sLGfaiMc|8-oo4n7k>8TY7q2gbwGD=VT_kci>g@-j$R&PeV5Sy6va{y+L<7FiF1h0nE}#^MVZCX-+leq(#h`zL(!WR6L+aqV>%SMPUWEWxj;94DN*C%m#aeC^K%IbtH34E>Ez+%<DV8Q&Y|wfvA=ufBMabO6y3_F7s$%6f$i_iUAQ}UD)&Bzi<dH(!!tC*_m_Ws&xW&Shlp6{Xi}LKWS<nv)t3j^-~ILjvtxOLJy}32^E0e%=EzeZJ!wJNCxwUvOUFNuLKS%XrIVkCSb^7m^Xl^Z=ZN!v`(Gq|gz;^td-{M%|1v)>`vq3aJyk%ShD3Z&wGjojWAAma$nt?5e~)RVDauKGGH>QTy>sH69fl7hvhte}IKBjtI3lCMM?`}h5MN?HsO<7jG{vQ0d?_b{Ui$Gh8lq6T6pk++EM0jOait&MTY2+!D;9t0r=KwGN6w~==ZBGWF*l4n7+>ttUv3;*`E)*y#$P`FwK+yR96vXi^v&J(FI&*~IWD1c5(%}y^6wse%`C@#xJ)8d$YH|s<?Y?izaS%N<-2n_Vr*dar9?8mEJ$A&$$Ee}jDD`iED+B~rwds9JQaSps76-=?5n6Bc@^dqW<dLQP8{W#`$PpV^O$|<irIB5a^E@t34oVD_;cgPeNq7O-#LAL<-$4U>qBsRu+&(|A~Jfoi0ofJbz=FukGSH?689>>_7|N1QW&%@N&)^>M?>bI07e(LwhG-Zj%^99f9Z$ABqR{mt=ucHgZxt;fo6}pmxuSuyF@kEu>Dlz?yJXEZv4Q`(Hm4yv`i_u-!PAVfKNViLGAO+e$51?E?+4D`kSAUx)G&Tf%MNbr3qb%^3RmkM7IO{Rll`UD*~<@;J<Y3>dKFYB>=xN|E)yn^SJ&*IKuLPIZj6FyM5sOOK%-s{`_s`PGR-)=#viR+pzu;xko78h}&Br|BG{9F3ug{ZOk*g3o!$a2~7w~f7lQHpX~VO;skxL|12X<B^qPpt66gN?wmTb^u>{W$bYgaNQgpVDt@}cR5?=){$Kv?sK~yRZ(mI|YRho{rmS3?nI(^6`S@EaGe1@U|Cc^HM{eix#mg)XzUKWn^4N*VPY>Y&0HW0|^RyyPQG?4D$rwAc^7+AK%<(%*H^rWvG1S=^lp$`LJ(6&n?9gBe#H1e9JpfCezs_eCeqd7(3@@t!egEjqm9NQ9{r>L9=az2#1m_j;iIe6M5(h_Z1+39c0Lx##m-@i3o=J>T2~mP256&0_BPaDWEQ>7V^yce%>D!uL5|9w5YTZkSkcozqBUexUa`l}=LMK~$7?ij-Ykz@2y5o0}&oA9Lvvla1-bVOxg<P$lep>qZG`e~4^Ta==&aRv}Ld#c8GVc>AB`v<;8s90fa{Bn<>?<<mhOcz0DC=Z);ov0fc=W^Ne|&fMYxrs^7%1#GjEe@Ae)#h4C!d-jR8X}f6t^_{F~?B8<YPmJmQF%^Cp)C6RF-o>L%DQd<?`u-u*&A0e*@y^!Z{A?Xgw!Fe)b)GLW8?}^(YvZsQTI|UR}2mack-V>He_pCP+>K(J-h(d`>5StO5*i^GyyEAPBp3{rx1w_RIWSB0p9xzP0@EC1bS>>BfTOz!59!VrS3XojI+e8Zd-tB4n%G6nu$3{N*O;k@HJG&eDH{$w@aV4j<Y*2BJ>wY74%}D|bG9{m!dbGLmlQ)XJ4Nn6JK<qZ&HAc223Vp<Ztw41MR7Pe4;dM_#!@%AMqx?$hGzF-Vr#V@i%0%X8`Y$)#84Mb_~V&F`7(zTxf3vn+kSP^3?EU3%pK4sIR(*}U+8Tnyu?gQbH<GWQ(h9HPQ~2fy6-Z0X&ZrMHe{Z#%ei>YyB`RhJzsy*dZO0n+^A^s)mic1*_w{Zwu{SUU9i@@HQz9Xy%+By;7#oo_#o!+@&r(GQ9j9`MOKkVE41g$oZ<5dYIJ?p*sid)2}62j`gQUol-g`)vp2*$r)^ol)m3NkV-<%j39t`+=N9wB3D>3t19P*Yx%SK1@WK;O{G!K0!DRqEXHr!w%u|fFG?K`G?*^cvn<e5;2z>5ZF(AKXVDf@~MxPuYQnTfgqt;^AZHpieHN>5R&6>=GW*bjmp>oK>_1q6tL|S$nfsvCIoRKRX=nOUO>$5<F|PKp?|Xv?p6c|zO&4*xcbtj9DpJ&LDMuAG)X-d9x(TOvuADeapPi`k|R4PJpU={3j3*?wYo?F#>%N9*rA5kR5eO9zW*@Cw{&cVgd^hluU%d`cA>1ZztZa!3bCd$cR%^~?g#JEC|BP5lI^A=j58p+`6!O9occZqkga@ojb`@l>&H=;BUIAsgf#LH!WO#f9hq*@8(09d@9-IO^-yn?CI`aEf`6Ul3~!SjsydT(ANMlk4=r(TbIUS0xg#;D%<`Q1;rB}ik5#PF`@O6|ACSrP==V!+pCX3K_JohK%^$mS>AdE@Oh<-%Z3EdJci+DZ3r`(C{Z3kj(je1{H~x9fXLz>1q(5@|&mXWE^%a)<$<OYbdb4a5^}Ey|qgC~`TC&->+DjeGPO4q;Y`r+-#S-HK6S0%%zS0XGDwIDuJLrWE)B*Fvfv`(*0`2fx-T6SxR3C~k&LdvYVjYugISx^>?J2#r+yjvyd{{k;Y<}N<5yaBW1-Ly%jKX#mL=upYy~Dy?5O>}_%nsmdY)ZddybXfqm`w$>rG8C9e)(%5#AhJFv7djqco{?z%aMb`#rq)0m0h`TBylh-cS0nAkL9nfFP(jB$d^KxQvkrsH#4$_^vnD~-b7Zb9>o#}#q2w|bLJ_;=-LO?(=1{triXFOm=lSSPd;5a!|bKb7bppryF((|)pV<<c$-8nrnPkFL)n?g-71kQcIU*=Y_W9fF;mVwhM&J?B3CrorYpU0LhS@oC$C?Y9plo=CTO)So%|tJ+J4D|+AB876>gYdQhufg^zO`^^WPiSOlVxz`+^Hh?wUyKdv(_YDS(xqZ<4CWUO1u7Co-t)Vc$BzTm7#ju`AhhS^D7$ViClTINzmCEgKX$%F(3nwNu0^z>tTC$9(Y_*1^|T?|gsEs@TfU#h<dT5>oazZsCwM*4(kg8B<FkdqqWN@^}-`a!*C35P~)D7p|+w6uC^^^)cB#x7}P}mQBcGyS~CK_{;Tq!9*2qvB;D%;>*P=EzFY3pZ!DDXzpqYvkX(4Nc~}^<Qm>`k!{R83wV^>s$&dzeKTPl>9pbcd@RyZmR)K!+l-^(UVD*U4M)Y;fIk0G)cCg?fyxXfL7j^643pvO4>?k+M<tc?bM)5g9*kr%?wmNK&j|mW4`Us@d+^}W(GQBoGyE6or@`+K1Idaf+dqZFmiGLi-Hc&y-zhzFKdRo(kQn(g6=)f_#&<<ICV)74MFNeLd6ht0{`{@w4?f1$%IRa`oESp#=+awf`22GQ<MH6{%HT<TB`eI))#ZbKFAH~M<6k8tGATo>bL-VR-(qi+H%~qSrZ~$?Dr|tW-(<{vu1?|hW318}HWDKt8CAhrD12jD3&qducWoqQL-7OKof}y#bbjgcZzc5lP_Eo4YCAdSDQkk~_NKYHslA^wcW%ACI78g=b}FwcnPvHhBiJpI<Kc>Tly8&;wq04edDJ+Ft%9i4i)`rkb0qV`F5V%8W72&P*)_Xlu41FS#?))#=CoPPCP^bi#X;h7j;LFGIS0MZU(T`c)$O_4Gq-0Jt}e_kT&cRD<NqD_hK_|V7j7<Gp#Qsg`{2T*g>$!OZy$9QZqbjM3l|rz-kvSo(6R6hm7ZVtd12mJxK3qm+&*qx(XnuH;U;~2ec@d8nvR99xw;vufA03d+eeD`bS#{>J&WpSbmtsYevA6_y7VY>Z^y!y)WAg|!$o>^#CC1R!n+IS7OwG-F5W&a!%-j5uzogg@A!?gaDsaLDwQ}#ZO^OL)LZL2xzuCf9aNaP(PQBYDtTU&eVtpxOkK=f@Ik%1NZq*3{XbYJYFzlS@Cgn75E0_0apQ;Cr`vB+TQ_bW;SbC1{-6)$7p@W6kKLXHVSm4A1I@%ip2Kr8dC5&6%nsKUF5jNxiI^|B3WTcsnF{{IymJG!l-HWM8zf&pzs!BNW><tzW5NQnRI?D6+E};(J_GNbqnB4v<n|E<qre!bTtY0Aq95SJd3t^eUB7*lJFn`vl^YFao>mdPxj;paJK#5(-Wycx3OB(E0Bh?C%8v~DmXS&dP_HjjFOQ(|h0p2nC8Ei^3=GuJ(?Y~}bG>u>bzVF_fmRoI?$1F6u)N@!E-qZ-n%-m9xS|Gq`!HS*4Q?)6O{jT`xtHggTH%tnWZ4rz9eQzt+60{-4sOtYuiu{2-Q_<nV13^{e)~;u^hH{8H%F|OnJj!o1uruN4sm7k7`F%l;cnZtCJP_&lwK#sKvP&>G>}8I*sjqa@P+kq6Nota1Vg(@)6SwshIk&s22D#ZJX!b*f-e2yCs0k(=OWiha|0S#Zb6}sFDC1dW(fRsgNSu*@XJt$P>|%a)K&VIih@xSX}nJH{+v<_py)Z~YijZFiu+PnfE@()F-tMS%!q&_l5(Mn>ryH^RdIvL!YQ;!#rV71uTi74(5d&dde>v&UoX2=g_nWZ$%`dds>s05kJ~f$Yg7`&N^@b}q_Xf1P3%nwiHzvZT&6;b{y2Ymy?C1nYrlE0JWu&emMBNHz)6+n!hG?rm5hpg!jTFr_pZ=yG(ZhqV?q~iU6F;wIt<ct9f<mP@$wb0HMBl;_&P7yqrBKJ7P;Y~<uVpDLc@C%Lv?Py!qVfMvN>kOz%VXkS@@dQ`5co*TAJ63+`OCxbIdFIl3Fo2t}5KwqI6b5>G_m!`u-Nuhqpx1!Zu3oabYzH3cY%J&b-Zqo}+V@`KfWE3%7KYDJzB;@$N;I9aj}IR9*7IU#o6laf;YFs3qXS<-u-#AqKt3YnH{0P_j@JL;^&C%nJ4NuaDou#V}+E-DGaQj8(#m)@W`<HT43^A58rXvyQ5ZV-~(3E|`aoA{B91<RVQQ)ED#->wv3Z0-}?sM9qWtdu3?3!(jV~rT9E^50ugo)HGW#Y>Rix(1L!O1v4+ZtK8lVR*Y||Z}Qj8l-ZIFYu9U_k@X51S~Jp9sFHbMRD5+)Ne$K`rB~7{{D`*1IFX*-<XOK)x}6G?Tu#Gs8WVSs*nve_=1X)%9*Xw3#0&XqDxeDY*A!d<EsSoalBV)98?|J4-hY<$<gCl6w1uA?T~o=;HoT_iWf0~XxX1&zj-pDf&x;Zq^p+d(9B51z&<_?XEDT}Luz*QN%Vq=^^$1)YYLrPh@7zAdQuP)Jvcbks<zLsuIQ{5H{U=KTM7aGnnQ=TENZCV*WqGpb!FopvQAgWV%tk~dd~}WNS(tPO4a*P~UNQ(;ONz#~kBWKwGu4E(_j=+$U3U@*u3oVcWxh_#`ivFKBR8fG?aqMVa&z{`(C^ymL+K~WX{*f!X}y}7dKS_iv6?zeEguFMEzFuQGV89P+}1<d>V~o|ScDe_dqp1P$wLzI8v7(k%QUHT90!@rFRyv#H`WqVnX~ZW!ds*ezFIg#7XO)r&l1XDoQda`YqZF)^K77=dt}vj0qN3g6x<NKgZ_#4#GgX6u`~7sbzgcn!y5f!Qk61;*YdWYq%Lk=bdOYrVM~38Uda4Nol<rk9&!f_GqKQ$7TA`HgbabN9;@+L?i0!{7t2?cdxhu`jp9aPJI>3y^n=_5L$IN5W~qPsc;=hjZ9}HgD=lZgbjbc`zN{u+;p!oB*@@hlHV3<Vh}zXAnv_w^s#5vehcas2Xe@sVk@Uwx-agbdzp&j(WSw{jF*xY7iVlghE5!%9qKG8H&#V#hv7K{fd8M_v$2#_LRUE&PtBa_s=UGyueqxCrqh4d}|K+cJE-^}aN`fc}Xuh5XMdqZzf@j7dxjvT~(S)(gJ19g@m0o$0WPl3d&_Gm7*K~@@t~*+IFa1m#l*QSG#Dk2v_^|FmTKI;TO?6K==v6V%Z>0_+2K{qJCy{!5Ra+FG@2jE|Zj$x)>XS*3kbfVR>MjgKjh}cWY6+#|U3kMzX`+HMYU7+uQC(3+^X(&#4CC@8#J_oq;39YZ^~4QVVYzc~d*_vHeIXkm2kCO;5WDakKe#4(@P>+Z{>-r|a-&~Yrrl+&mGl&8il{LANae*%#OB$!r?9gGDAaUa$@BQyU*<$6k9ah&MU2M8{5YqU`E>~brKC#?+@!y=yo5}vZSMA)j*j)wpL$Ae&y|TV9n#G^BqRMVe`1yWvohyZ969St&n0}Q0@CJSFZQ_%icKHgQ#D;Tm}pF%YsN=~TcH-tnxm1Y`CFm#Wt0P!yA_If9a8*)Y}q*ybXYi_za45rK5Ui0D2k-_Rkn|QR;oI9`JV5KlKnII<RT;_u=5k|RB$KZ-@HL4y>>S_G{Zq?OQmd8JYu^>N<~1i#%?4ViyX_#R=cV@rScmUiM5UDUR9y*dG<^oMCN&soJ)ykc+ttQux>KkFz{7WytS5X*K`(g4PVJMT&!_*msRD0uxfcIdZR^6@A3(jnjgvCWJNRg)xt-_yI+vV`+VUGZ0dZv@FOCO?=O5uy!iFPN0}S0NF;quAACly@bCNCyRO(-`UoG<$5h>5w_dTQ!0`dK_%m^DHr<LbZ?Gc@D8JoMWBE(5%w1%TMVNc4kF54CETYUgwM)ahx=edsW;Z47$05$2^|Y`>VC<lZ;5GK!q@hQOH)qk5{G=nASiv(ak<VGK(xN$=Pdmhs3f2)n8+Kjcey!X`%Az~OTzxV3S?;DR7P!12A#2mLv5lUV)mgZpE8i844r57|UDY*k2h5uC_ju*0W^RMzFZKHWn)|Y*IFc;gzmhLw)@7#Vj?L4|^ixmQ+&eRxE@34#c1LfC$Zk*qiREUNn6()ov4cRRja5=gNC;H{$)4l_W`lTF{e?Rj5t&c*7w%cyJv<^j5+sqWdYEby>EYpi{P@|=HzGfw?Sx}X91OttE=zpU#wD2-@IZb6lVeP4_=4A(fPj%x#St-Lt%@}C0+|qy-hU5%n$$txgdl|Bl6VA`P{>_1nKleY49w#_w#Yc<G!)Fmh9ZiYk`T>iF~f{~d`5Z)?ec>3b9~`?cIss=#sE8Z$vN~qPY4j1xVj?!;5WLP<Ro;YGBhaQ2sjggmkARKLW`O)%P4nImX;v-4JX=rBDr!R?+)teZ<;}xeSAkN_kUle3ub@5k4YiYzLcnA51Z}ns&?UnC}<zoF%rxdLPWypV(svy2mwY5c=h45^peYuoTl+B`6Kt)%=Uw*`A$IQV?y!N&^h*v6`EOIdd1~**Znwa?y}hRBT<H|2MT7|jJF0Psn7+{_YN;|fI=h((Qk6su7j}2su5Q-c}6LEtqDIw8{maw^OH&j9{4bQ=xieQbbxgtM4S^LhYlrU5_tkhZ6WzeIP5v%fMKRm5VtMBZsaGixqd<>xEI7tP<7IcnGA_E{jLeq&3{wp<o3eQ-8}O0m<yCZyO6rt@xE__dehB8ZFmz_3&6jDh$@Lp36=RAC|#)x>L3Oj{ts8@P|7a^0M08mj6nyHP5W331%;!#uHq<MM<C)TeCd&VMH56ESf8l0Ce;E|D6-fLH_rDOo1P&sa<bT=O~hg-&|MH#S4hc&8B@+EvQ2RhUl@q4l^=dCXb1X2M<JMWW^>A|1lWhi_fR~P*c<@%C^Unt!%U5*tczTcBQ}k3VY+u;2m!DA_=9H1kxQd^I&^|h;f2siF3B3f_s!UM24WZkeXOv=wF&{o`#4XAV^NqT9N1H7_+Y7lA2Sav9HlLJHHAP1>jDhDOO+i&J`Qs!5QiR3$a+Ev6iFhJ$E+0+m_hd7+7(p}u*|P=Sdn>k<mU&(x~E8rivaiBid$23?PBCTQk}zG^vMS}PEvgOpFPUI=snn`h<xBNqxdb6I3ck>26)w*&fE*FDHhH|Q6#FFjv-inBzV|l5Dqrhbyk0CC_)TF_@kPh`}9E-2vIp#tg2MpeT*j7i3nKFG(i9qX{LRm!+~%`Ds=aUDRw)Dk(LV1CJ1`fsDN;+Ws=@iX@hx8DT75X#>pe6B8GhoG6)~M?3QlJ(8i8P*;9;)s?30MtMck_XhUqdNY5yWG%ihQeAL!Tz(Hj%X>M-N>Y~%UtTe()CfG#n+7qRAcaN65kP33|G}EqpPu1c`LR=N9q3`gGC+%Kmk{cCR#U7s%F##-mhGLeQ^GuOQia)6=+{a2=D-aK*;i|Emh%RXITBNaLYS1sb@u0@l`STNHEtib)y{$FCh~!37^wQl+p#02NY1Z`mk*vBe94y*~UcBZqASIAw1bG+Bi3LOJ(zX&2)TqkiylTY7kL#LxWC4hIGB!g{G6|`#cQOcNCfJy(Vx(nH;ijU?vnL`#=Pl(a5kU@+WjzX&kGUm?jTE7k?GtWRRR|JIOZ!u%LU?*@DRHnePv}b3U=FVmQ2cEzgLxF2lx4Ie{gnNHxnZ&&D6NTG-6zJYxXE@;7!~()Eh6d><UJ)5+hg8I5vpXCMhjQcRk-l7K&jdjKbuotTf}q<QsTA>N)iOv0hu0BJV|}xwQKy9vPzg;lc$UlY)H1jP-!svjiR-~jj<F3rGFj;uV$CrU?D4fRp>uYx3v<GQur9m+|o@^#US|T9;VZFDZNwtExDFEBI%{+AR*Ia{((>b9@i{TA)LlPDyveF9VyI*{_=bHp{=DzmL7A%qil4(q@o>GPd>Ka3#~0z^blSvUz=tc!nIT9g!Msd1CiU-a(qm%$;))rhfVxVLAu}4Ml0?wto}GRO;H;xi=<GR>)+8n4^bpuiwH4tqTZ+O$#J3hT*4lRjy9x?&+cjSVr$Zs-E*&rj<N~A$v923h=&JzQ;$pqfHx^Ae5A)ZRThxGqJeRK+{T0;1<?c?C&f7`;tFtwr-0-PRw!t|oUjS%wBqoH`;!aH>5h;#!GZL^z1W;=pULmDX<MO8f)}Gxm2mBn@SoK39~xdK5QF8|F_;zbBn+&R_APZhX&#KyW37j;n4_RWc2f5*``LP5t_Iy1JPf`4wr~YFp4e6c7m+G^hCOw5C$OktimMP0VVeflfvchzb{w@_JbIO<;utIR`p`FR3gHu@O(=KTJRqOQ77_AfPpGqzO~3~(>ZdHw(Q!Y0?O<OH{pm~o!-O;o{=Wz96jd2=i(KhZpl(T3{z5b2Xi*DH+x{HnPftjW-ZXujOUNb3u~+oAvARTC%-;?V^y3m=a81CPBetH;d*X&_4RH9ffk2d~6q*)Z2J0<VP1QXiK4(ZgkEk+3&MDwU^(7+Pt`I<!iW?79eDV_XP!pqvMr5SI4AFBT+z}P9!rF&@*vqab&(QYkMHPh$hdVEcmS*;wc1@{_iq?DqJO2&I7CmufxEewO^SQd2kchfZK-Sl2in5lJMAhHAAgOZA$WW><f+wIlRMn@AT7<Hta<p3-C~8;A<f?$uXuA^h(oabeT_9`zAwoW}N__By+<V}cG+&Bo+AN`<uaYCw1!ZCjA4A5xifXOs?s=EkVzg5!#AP_O$O*lY%!CU}5BiwfJtf%!t(#+N(x;EY;&r7gHj8{SPDLBs2t&QCr>^rs$D{O<^tvwsNB#I($QkPPY0|mFRg<5CnCht{<>j7)){^oBTw%unQ0#5l{pOptX4t7%J|-X#{Kl6Wbun}*wb5v|61yx^I}Tc*%^I}6xhiB;Sj7u-<r}4;n-(1VrHWSHiE~tha}eH5rBw|3b9rswn9*39z_A>AVvA;kR*=dff4M`~N2c$68Rh_HYcONxi@*j@TtBWOn<MxL`@kaCg^S|~1TUtm-pk9-ECn{S$OZ8uy9%F7gC&R%ub&E%^Dca7ujbMl88JD~3Ya_?u<Y!y@6AONJHi?CBEjM~y@{BG5tV+4&_JQZ=&*Wca|G78E4v}7(^KU3-~^~v-aYTOh@oNpSeilP`zjqvx4|n;_eJ@gvDQr92$2qvH$jzOv;~1<12tn>yu4rpkmaI6Sm4gjW0<AUi#vQEvW!&`Hb^VdGS*|6-U-wfc}9gI$$ng5PXhisEDPmjVUK6W-jcsixY^6k$5x<%e-O<HW@Oq=TBTl87yz)PRJEr-q|Ct<4ab&5#*m0;op7W;V%bt2Wm<;UT})fe6yWC?u<gfr^8QcVRs_D^UlZUKoj2LN#?|1m6O``fgh<I9kttXbWf$IDBda4VCS0M*HK#}_LfjFK){AoyCOD;q7+i*6mPQO}sV#C*H@rw$G`aUx;;s`}`-fAs1(9(*7PQ6@27Fw90ZU-80Li8L5bB{}5U0R67bDlL9Ay2@-cH~J7b{nkP>+BNIdt74!wZ)v!ZYolX+c$BxJ1(hAHK*s&oJl;fpjrQDq7y;cbIvK6xKfB?6E|EDUb^o@Zd^KwifQmxzilTgqmrBww6Qif{2or)U$ET|BxQU5yk%tA|7$<SGhs=*y{mCJdicb!Yr)(_-2q_tbOMSp?f*Ltm^(%)pJ<}%_Hm*3it)MP@L4>7e*R4jZl8DpjGI><KIOn@u8y1zEHt6rloeLB`{m?`hI=D-;c{0JzSwqu4tG5KVb3g7y1hMqF|Ke++QkvH=)W^`E+Q+SebP{Km54M;V;=gSCK|HF=CmF88-BIxgsp;C;QKHZC?dGm_+@aMy>!aGUOiHawD<?*B8Jv(>8>78tEbu8?eaQ4iAE>fQmF)v{U;z+sn(>JfTI!*E-0lxW=Jy!%b{7T}%gU$j_RoiS_uoD>K-Q9^hgwqZU_1OVqf!?yEo;3uwC?(sze4FzU<vmZStYxJF#!mEQ#cx~WNTrOF~~DTcBwXASpogr^~pQ(Y)fekU`lpUBv4Er&G@IZ;@`p{R`Y(^8`h7?LK-f<X&{Tq4wFfXaAs<cT(oQfnV29OOHx<~YdkyB`Pn!%XZvpYG|8HiJO^$4f&Xw<o#=66cH9z6@$R!N0`Q0pR2I^Tk*^3%*b+()VFm!#uu~jV8Tl$NXn52y%Qg{b9L3ilqQOskjH#7-#PSHQ1RmAsWM9peVt#5~E_BUJ&Cy^(M|wdeSa(vHO7GiaXBpF%MX=_$z+4;e#hufAdco9P#z+hh-r9S^mRpOammQPsRFabQlIPJcp;aad;R9VrSz~5Abk%B9+PZpKZo-A&|oziC*}!@pTWvusabwb_ZV>tT3Kb`Yhkw57dZ7&PsQ>bLkwO%-Loin#VX<qBEIGWk9obCL&#l-sp!p7&_oC4gL!>YdQWeEj8MmxeH&<48nF{p6k6m@%~I27K>|T`ebnVJzZyc8W$tHq;Io{yKxvB>*H+<B%|50YF{J`yO}-POyduUE=2u+&A@xv{+{&tBK%D=nDKbOPYm|<04L(86ud>($OOTQcrMYubS1K98<B3{__KT`yb=n%3s0i)L>h+YBi+4cn<N^{NW1V9`3R=#h5w1ubK(y_s_q{@EO)_W#j*J4@>sgx!#}_QfH5h)?Y|jFo^PkJJ@Da;W@x#$VgoT^a(EV{tDfyioo`==lk5Lr6KGs<J2p^)A;YHQ2?SIMfx~U*C4^w$ewze-0g_iKTGMNW!3E*k2cj;jL*RDwgSb@!!-IU=5ko^N73+)zk#BFoJixd>qC_ek1h*BU^?yaW`V(eM+wNpnZ`2593w#L#N#^+90T^5OXHVZ*z8BecK+(hxS9_zYJKCk{_cA_s+FPJi&Pv^Qz%1lEptKzzOzxiN@mk0u4B*gyn?aoiB9u2Mv1f0`NGW6#>g-Kwo6z89Z^u#t2^yeb&BEFC3=RNaCOYBaK%%>sYK58s%(f%Pe3<Qr6NfJjUJg$7CJ?Jvyn#0XfBrnQ*p5V3BALj_&m%4@tRJ4`QkTVrz0nD$7)Ki3iS@=wx(vpX3B12&o1y5h*Xd~@8%5rOSJFzm2a#UStFg``a$!8$4~qbS#54QxU0wAX$@cc=j99MM6RE_9*);Is9a^d={trcO{g=%7L>z@fJONj;w+UivM=q64WCnU+QXWh5gTc@n&xNA0D%&NI&LU1AUzMgftT*F87T}l<%aJZnIr#|CV=#(E95hun!gGWmu;OE0TNQK~tga7#1?7`ZMn45`6<J;UE5ko!&riBQWheS$ce<l#5)290RxInvrC$+}s(}vK9Gn4O$H)M)<cDPtGl^@FyRmMt#v<7yXxX@2gHqFKHSM%@P>gJdL^81O7~U+DB?G8HKg>o3qXTFtRIf#%uqR$xj@LN|f&=bsP9s|DaZZDD_-F6-@m=p1+?_K;+|S(UhPi+-`?Z4y>jqgN*4HYu(vE0Shy=Ovl-iTK3pITw;*jB<^ie4LXbSORnh=IW{&f5I9p?-G`rX;;A8EH>pnX2LC>gL|dkiG>@i*w^YcI42KokaolH-}ONuKByEC@t5qlSu^P$z?IG0kR#3H_FYko&}l59+d+cc=jr)K%MO3+izQ8YoH4j5f-L|H<Mt<aaafr}q`p7z5hpxBUt2BbNjEJYOJv8~oi5@hNnKn%)oX2_FxT$v`D{j0wk6mjfBN3*eR}KMl6?_Y!>%T`_F`1XIg{H-;Jmgcw*ZLVt$=b^cp#v?~tlNNH;VL6f~0kW*g+c-(`qf>gX0TPURAe=+c8`-kOJT1k|yB*?HlNPlo1T(dh2Wb<1w8YKx)Jr@C|v#Xy&8(#xY^AF%iCs8K$f(qI|i=n3<7DbY>dI!D>yMooiU)f|T4ZFV64O&K+7;stD{yTwN`=iN>@HFqnx_Us?b|<7;u8UK&NOCQ~xkP&vu0sl!2F~vJ8~j!;nsT_AE|>gRcA9~?QQV3sLMomdBoT;a6Rte2#a^1DRHC)h1zHHBTG_MBuIOF(0vZa;5}B4@Qg)DC=kgu=?!QDFMUZA#RO5cKIr<YBj7Laa4F7_y!+(i#mw=OOPh`$dz@Zh^d4>-*(u0%os_w)tfQ-C>YmKJG8yMA!XS9Kt08XU-FF!t{{;wb|q!b(RWTx8>2C2M6KM3US<M0RF^e=&bq%dX@91A#9j6#yg0wV(iNs=Cbc@5Vt<b4Cqqt}y^Gmsd$Jg%b_mBO)bwfcJoDQ*=NyH+!2J`=3*rka-|W;8f+^h*&LRUBc!rAZ8kDd@b>mywjtgg`Ie`uCgHzx&gzfBnzz&L%w&iygoJ{zk{y@ONjkUU0?h^yl@n$;+WCcI5togNOpOERLuE3xI6NCc9mE=m$(x0qSTZ!x7);C&MIa!CBIB=yae4MiSzcm(j>D^us@}*N%Q<6%5>{0rs#xdA^Nj5COv=4!4Ya>j2K78r2D31RpRA)UZ84qxf?<ZFB&xP|Y|HO=ZF$3VqXwp?(ZPHI)ol`GE(4&4kCYiG7vuKd9T{$>`mf0b}rX9Gq11&?dNoH_>m(Mf&;^-3cX;G7KSzQY#ET@OCr-Y=@uoy&47+c(&BdnmFkOheL4zIhy1jYexS&TS~*dl+hXt!^g}Jf4+hJ(Qb@Sh6DNiLB@`BJHiu3(h>Xqtv8YB1dRwcrjrDg8K$otC30Gfiu|TK15zR#ZHmNq{t|TKqMDlGzi2;nMUC)!H?Y$Oo^`|KKq`@aX#&){Y21~&em`!WIKX`5&mcNtez-ij{cLZ4C`2BgY97bXL|tbay>z+#Sa^z8dZWDw3RM}<@8G`_MCj@Ku#EN<T3h^e9pp~k3hgJkqyLQ?5kGhl?c{C-Kmz7t@gR!bzhpr3#nEj}bY?l|8bGX*+Z~9elTkA^ojfZLV%@n;J}M6w9ZFKtmyz?uXqO3pPA;{RRul$0rzol=1k@Wwm^pP=z&3H}-IT)vaB?@|;BIH(>d_Ch3lnx+b}&K4l?gUZ@wk51C<K@bMTu({krnb5*jLDzFyU?ih0gQmZ*X?>TXW5j;IzSABE1xZfP-gk=zR>tI85#)3(P=o;?jG40dmHOSbiusr5M;t4gqcxN@gI@OMjrrkxIw<+58PdXX{YeyX^UPZ%i8Uxey$-4%WYs-WZxRfw32p+VIjvG}m7-qpG=^&?riRi|$znewuh3PbWk`-WR&}<E32}A~6q+KK$94$o3Fzo8hB{gz{a~9upWE$r5HHj?$X}(A-D3{3@fxz~V2$I@8kmk(4BEB6Bgw8Crs=v+6+f4jC0)=%uGnT;h&c8`14-3TyV=+2&w8F~AlC`5=FB3lGpS;(?)1Ww&AjQ9Oge80!ozlN$z2b~6rgt1C(uGdgg#nWWERbOw!!aQv~GX*7KkeP9)!pAd=m{h2dtR}C}P-ka;spn0RKFRz(_$s#dtA{)hD2NGbF#)#E{{4hPAf>>=8{sFUPx^gYW219*?D;4HhwAqzHUdd(gc2dZ_2bJlaZvG2)atAmn2OIb>3mi>P;eR&!b5{xJB?z6@NShaO0wWjb#KqA;#*9EB)z_n}*aVe8U_Kwi@Ugy@;C0;;R$M=&=e&Z03=fPLiiuOOJ|I1kiEV|PJ9CQwxZ2r+Wp;EEiJU$3^5$6yIErb;5-iq-wNJ5Blt`OO2t^4$W73@IdDVbfA7+q|;H={`C0HbMi&LT`DHVx>^+1aNe~cD*H`a$~g`{$`u<S)hRo)GIP<<`KzG{zAo*ScoRXz5H+^Hg-c<7p<gMY<QB=+L%35otCGOdHM;?zIgVW}O!nj!sw%kF|*^hJdWox4UvX1<j^2L6MU2g)yy&-_S!iG>-fnO34r-HZXLIuj(ecs|d~1D;HBy&I+GM0FDW6Reah*aN_URAM71&9xLF>Shns!+=eN+7SM)3w&1X3n`b-X;PWQHDKdm`~lYAhxJgt#kLOAN$3f2q{55FFbypR<vhs^wdAa-`5-+;c5II>WAM4q;5qaQ_CRg)w;q(~I?T?R4K-GrQt^GMIP(O2;ZBV7$XN+FC6Pf_5ANPIuoz+8%*a?t)t?j6hV@(moc?4+=|#Q^K42yBXHExH>X0su*RSvZC<$LIfSvRm`np*W{mXd4lKvw)n2WneNw)_;4!Q71w?P(WG(@Buo$#P19RxxWKah-1W`g)f?IQl42BRh2lMUb=xtTJwoYRy8VbffLJ^GG}xu%FmHz>D&If9f3?sGPRd@Y4=bh9ry7)_gyjRdI%RHg0}U>UU|yWHi1NG+~SMVF%7tcM09BELz2O#$L4Euytpv890(b>y&GBjJH6>cHSfVvqxB9NVBwjgCyDRp@;=Dv=6+`|yZxf&ofAL_f@C?y^D>hoB=7(KMfjLnK{N^^*3zm>7TCo8VC2``bYcU8gU_-PnNVGr~7kU%4F};40&&=L+<J>8aHso^Nw*E!E$1egcELDe{w%0nMvK1^OdvW#i)26t|;ydvGUdQno11?{xP@dC6U8o4uJ|G0M;PJ%c@16AKhhVm@5+z4}Da5pXP4a&w|Sh1J!u2-bj{F9OXuG$odcv_RYKJP)G99TN;?T~lYrsez1$T8YYQl8;2s{-{igqRv5ID04N)J5Azj-Ww%03<B^j$RNyb#mOJyP*WO<bi8-#OTl%5p(8Z~tfMbVkyJ2by0TF@Mbf*17Gvjh<Wi{8;e5e<>Bd^ubT*o#xd*dRI@MmV4q|tB+N_>Zrj_@`2B?MzWj$E8SyUo%DIo8}E(3#ewv+<pe2xWep0cpd#k{#8()NkaWVriQ9297Cc$=H_dQ_>~Pr|fOoE~+5HI(dKA%0D}Oid=t6$$F<iQ2qGFS%oSX&x6JxFO3h@R|Rk$Gnp8^lanLW}KOhL14hn1b%4K4Oa(XWv-j!1pzRb|Lmc{Ay{)h16#=j@nf!Id4G)E{7$MYHo(THkQ!(ua#L}2!0o9tM|Qn<F?!(^jSgbNw2N3Z`gz!Wv1!1Cxt>rln?AJXkhfY41oJ%~4N4ra(orsAP)eLbTZ9epNSwYxRSTkJCLzOEl;ntHb3%^a?a>O!4UjD|c_UaNV?=3zYn2&5Qi=SD51HkB0o^M9k21@5+s*9xhxpQ9;@42%m4645tbed4?XFhlT0^l_46kIUFak~MQ0x@LTW+p4fRA!Li+{ltgtLmXi7!x5zGK@N8Au02!9Tdk!v#b65A@CQUJw-Vr^xhvP3V*B84%!HDJRN@u?{#h7?rZIM;O6p)vO2vp_>_FngHM4$YR!y%??nIU7*XA4C4j)>dvEH&ILBVn?k_|N0%9Z9}I{j%Cc||!T?61Y5Bl7fkSdLonXf=IKo9B;p(Pb+BC|A9RaT^9VI{8ILw@6H7v}V#tZx|@kDO+<vz?}yv0A@3b90PQiY-T0?H{WCBz~L%+!L<1LrAh%mL4GSyT;zLyKYyMvyHMr`wZ}gIbRRa*Mdvv+lFfpopkMK*gZuMRA+)7}W!+?1ny;@p?jO$yFICs;>~fqdk#Lf-gZ7%0&9GZXqU$t7x?pq|N*eC0jJB+5gutlrA_~+4sz|Umt9vog@Q>#rQn%cKc-rN)RPv@}g}a3da&p^n=^jOA7FA>~0U&>~eG?D?=9S+r+XUeZY9^!vG{K3*<~DG8pYn_Gg#}kRsXK*MY&f9Tf+(AtWU%@-C@+&=4Ea`OW!uEcPe1$HpIJ(ow5*<`f^O)4!(q#mop8wP$-E6r93Ug7W_Ql<g(n2<qBPycAHi9!QDXWN4<zWYgr_SHY3Mf>dhIj;WkjXD|0T#fe)pR3SbHi}xxN{G{iEK^epPM7I-&gu(FhZav0>hs3Gu*=7>c-?Tv?gj^9nsE;Myaz)`a7O?|Stn~-M9}G~4*$AIuu)8@v!(ev+pTXH0s#PD=iktS+@n#SW|8!}H2K({0Ju_TCU91(~H}c2M@>T$yp|Lb)uaxY2Q`XZJ4V%HLzH+7xz32>1>DZYc3xYFPuZJ6}uWH2y_T(dLw%~zhXuP^#-#RftGw?4~>5&(ap?11zZ7#Tg4C>#E$6$@VYutP1L1eI3CSeCYGzM$@Wv%+ei^EW#+Hsc0Gz13gXxIH*2m(XBx@DE&P#)AuGfsKmUfy*|ryd9fyZq2veHH@0P#=HqJl-+C>%m{(S?G}(cV*BE*4(zUyl+2vV^2S|rrz;#<j$s?rTg}Sb!+0#89Dx?GGk9XtyNE*$M0&zY5VChFU&gGsu%A4&(KJ#p%-|C^{Ek949)@nV~v-YB=%9+ntJK}X3fpuZxc_gxxL2YEgou(jRJ@8AlSE67_&wXt%;Y7#Wh}j5MIHlKD1v}tckJu$vfx4cnG!vJ#$X;&gsiqan&gojgSiUgSE!uVWT`}t-J^YQ?MRAv_>bL#VQOnKqxdGtu$7Dfd5_|JmLRFV8UN2b9@(nsZ3b2Q;nfHd*Q(^mB}X93HHcO*7FhP-ljFRY%QO_i~n8VH$q_(yq{_UngEZi*}PRKh2bRd$3tKe@VxV5W^@F5a=}?%(6JG$gBk11vmh{nb$n<)_#p_20Gz?n${tz|Vj@T?&RL}=_Ufqt7QuORXwAI_Ub9Z_N6r?E=m@ZLYr6;}?dxNb`rr}ll_6_worzFi|G@x_Kr%94A9`l5&iil?YQ;%-2Ucl6Dfm$lthJ}G0}~bkEVw@U7^Ionn1n;HCTHvGV+stRkw4^rDl`OmgP&+%2#ui;YkmSA1M6G>f?&UUZ%@33^;(lpt%>o=fgm_PKDFi_@*6<M|BA58k_`H3I0&~RFqd7}w~qH<I%g7RtetMd>fOOSb2t!!H8bjzS5VbG*#}*1Pj1$$KZODypx7<n2MQ_883aD4k4(d_$ZF%q_IlL-dBFP3-g^b(jCcq2xgAi~_SAw?Du#j_)K^BF_p9(7XKu=QxYPvXfCtp?Px1H6pa#HS)`KNvq{<Ln1dYj?0vk9hFRZQS&PK^Py@%@f(IJW|nkynF2thTdKQGzOrtNomt1?IO?FmQ-e&e!$2G(}P8ZYrf``MwjKJAo&1y;dE68E_>WIsOnmBAS38+RVRuqWn$gg`&*MG06C6gC(b%+U4fcCCEqtd~L8!37322!z4~0GUAd)whp$v#i+h<VN?b`E5}3FiWlc#>sD?Jw#Ljqkz|>Q|6b-aLdsOyyv_`Q?Whb-S!0U8PD;7zTrvv2_y@xns<O(pIU1bLP34=t@UsU*2|0JO{f#{k(8H;mPui_@obZcUpqOipDx$)GvZw#qJ}>kiojZ#K;|f&T3c294OCj2kN-Ak1gvJ@uxLR$BYZs8(<5tPUqKSU&mbM`dwYfn`GOlD30Q_)gh{}(ya<i}^(CosIKL)f1oi4Z6HXuILnB~W7B;{PN8o!0spT8RR0u#40CkDwmp&1e05l<Sml}beq#^tvFE)V?&!N}^yox691d49W;Ryua!<EP%x^nB1$OP8h!^Y4s2m^4qz<+3r&N|gCU&Ct%6am-+;Nu8Rfydw`IhEB5Pzc0l7U#ijQWl(5dV4YUfVI3?pDe+lfn5sL2)WI|nhk>-U<&hipyb!W84&Wf^aL()t+<J9<6^0Puj(xCf>8-OV(r8_Uac0z-~0@m4C@}IGwXhs0n~V{I3&%w;a1=Y;4-$ytd%kQ1=&fou*T3*W0;gD`Nj49ZD-@uwM&-ASaPw)7!Dc$_MkQYqcwAk3<va(CwcWq0Z65TBW8277D=Np85Iiwk&)VkG3HLV<o4{VTCv178t;yMUEv8ghX&wDS@((qlXh$~H~?N_eSA;<6^-t>LI4RsT4W|90L@x6AOY~Lg;Rwi^&<g9>L<tQv5NzM|7hfo+2Z+Z9Dw@aC@f1jk6@RBIre-SXxn(Uk76|V76>us>;M7)xKF@0YN}6a{1?FvxLKQTJcO=30#{C-^U{s}*3mA{=bHl+3=PKp(P);-pVHxvbECb39&x>J58bC?iQPx}3f&+4q$K9Bug72c?4AaHw!FN}{k7to#`x^zI{RT|!m5_j!$O$d>su$_ev5_p+WJNKQbrJY&?hzZGf6~vZEghoc<?3p!isk|c*wCY{(!Hq-ySMAeq3O+<8SC^r2*m%OdC@xe|_{g_`9#~p2zSf?Cr<3lW9{6e|@x|&t&Z2=P|yS{0;n#R}=a~{`P%gHqX7bcTd4&vnMwUUHd!;1b|anu!er%xJr|LeQRxrr3L&KjsRF3JM}@XFpryB_0=n=Qx4xU`HemLXcNpo)B}s=_IwP%!LGG&=GJ_1rX+>!;(TLi-rSkbMDUFZ>B{FwhVZ&%JVS59=Lm&;w8I-Ux8aLHPYR83^3FlwmfkW6L;LXI9dJ!hna#e0I}dDO?7z463b>!g^X~Wkd*HA8_TcZg=fiN8i?!;kzuTUpD{7DCc6&Z07}|JpYG|^z9=^l*AHC*?oT0<snw!NCl=#*W$Ua|lJ^y44&)JlW@if=-Z)*A8{(4aL7z&i@_chn^%D~jJM(^?B0=@Nu19wK8(z;lGu)7{ZOwXRUC*kR=2hX)uT5CLBG&R+WZ_D)=Tk6GS;gM2A7+dMZVre9+6jK+yQy!~NjaWmojaLtOOTH$0Yx%^^PjCXvS)a8w=R=z5nX%ZD4(*=jyD4nsoe}<GprM<csb&rHY<R*TCY7mOo&(3$)}%H1P7fcOo8^@y&bQOh9}mB=#5J|WgOGC`Y+JKaFhm_oXg@sLjMms_?PML4cw=cXq!XS8vYb{rEUXP)%qnRY+W0QUc`0b_dFM0{(+0#xc$>RbE;*YI8?PT=ib%$2{k`ohbeK;rXlb|RC+*dTVKH0T!_MJa4#k?=*X`%S&el-l-f(05VdL%MMP2Lm+N?9V!M+VVSDwlRJ?r-Fq74EXmP+CWC}pqaIjDV6r+TgWz}1wLjs;TNl<*4aO>aD2LlO6O)V@F0SUhwd9X07nudjjsxC7*KhPR!cDoy&(t(5{M)zN#JsSoXeVb_8lbo*e~c`}L~EeUy{i->6GWey+M_g~nnZ@{F(h3poAu(jd>x^DZ^@Gd)KE$cJ4i=*};8nz;%LOjjf468#YWMvXOs(L<;JK%uG>9}3YTR+TL6C3sUDm-s2>|50x%*(CjdA(QFSFVW1WNYlrQtWfaDL(>6vtK-hW#Ga_e`I#zOcJl*%G=0Ui|H4Xa)C2e@hzreBqjMCvr6QZw4i6)`EeSJv-?xdlyJU%%)}DHSsS+IrW(sntckKS{G+wAW9@G6qOQ6t+$n84yT`cynP>J->mV0p@MZ>Vd}IzfEnFri4&II^8C9S7sa`ExJAz&<=>WG@m#k$Bwd=tgK0Q4!#ql2`+UTtH<{6eofN&zAD2g0f((8>9X!Mwcs-l~<@{WmCFU*6)s1>KIxtG?|OEh3c%j6c5b|E8|SJ$c@Zfk4Rd4cIsYjT%W9(=x5yob)w;vwGy=l!rXUg8o66c4ba$z9G-<656g*w0twg=kUpHtP1*!?lwIYkLHiX>A=_i|@o0B}%d;0RhJ)EgWdzstaDJ;J}tOY%4KgPfo)Mo%wy%S0M2DSnYT3(OY=14eJDn<CMq!YU0@&t1@TL&4Ydu+M%Vb*-m-R8ZBByV9+V2`mC|>6I**o*3l!9eDkn$ECaZ|^glzxU<)@E9@j@U(CP*8ynBKhtG=}+r+8O_#BK{V__y}f0UO4y*(^<EWv)sq)wSex8{XT6%@G=Fe%4tpczdwx+ne=wLv9nc{R2q#A-4;=F+OVzFKKPq@W82V1-r2Md3}A1ZERl;wv4fs8?P1u4cHup#c(${q*~Xt{j}ioJIt-u7?7$AaU|4!I$kRuT5HF8*EJV5nYyk;fQm@-|AyXvX~VU>^1glw!qXdU+&YD=+xa)}9J6@SKY_x+53f&f%2{<;Tcdl8XPcfT>qdE@zP09dSaZxxZ?RTJ>X$cI!wjk%$J1X8>*R<oN2u{<y{%ep<8xZ8*{=~_l%GPoN=8=Ut$KBzvq%&?_I&bh*Imu=Qg$Wz3%r`Y!=Nk|Ly3>5N&=3e3l66jMKWySsWm=l73M_riClh>Zn&amYB1(8ifC9ZPoUN)>KR5yLGoB*N7n4V(4N1}9%?-`#`O=@<^mW8PGuGRXwV{!#SPf0z4@kow91?$*T%64_i$c4$3jUhYykqhu{et^+0F>CC6{@!@UkWfY%5u>_pqjkzAS|I7xzc&YY1KhE(G9!ug?EiDe(^x5c|B0FKvaE33m7Mwc>33aIaQ=1Ezyh+QUN9l?m(BV(=2SxCt7m{d^iuq&@`R&RFBgDeBvDslK%ZC$G<eT+esz^&*&Kuu}XG?ge%M=UovJtg(3CSsmiVU)26A6wAcCHT6Pec|Nu08S@z7DL+yBQ7gW;wvX#Oc}3XJu4kXN!*yM@>lq`@l<Q<xMpBC61s=%(=__e>#!nsXs*H`EVpSjKsvgY8dh@g*mrFGmKnz}$q03oBO%Arevom)$*G|@PhZM*(wKcOB%hBOLFS9jw2n%TJJ?BC{UmvsZBY~C_XEii2gYOHD3hnK6uxVM`{Bo5m>U{mm_TdY=@}6UhhE`?a)>5vz#VyKAUVCAi^&I&-Luk`ZjKSHc5>9Jv33+(=gsPZGdXh<FjULv@Pg&W)dDkBtStrlf`sZU|Zuj*mi;v29c(6yA-?b*5c_Y`NMVWuC=V!dXsw!3bStUaJ{mJ~Z$|Qs~D2uWaS}KYcjz@>}CWCwmjy5+Wb9%}*G|-5Q9{bdxQ+{MWzhB>f$4-IlMXt|II`2;PHe`Eo3!Hkl1(_WZZwoS*E9eTA9)Il)WUgCaabd4+3t2@0Cawvr6(8dPm3}}!W$q=KVH!DD%iFJq>=$oXjL>s*yY0<2*5IJxMEj3Oi=oYF%}wbHD|pk}cnlxnJcps(m=~c!>)u9V@#E}~y}WDcG3MWSL#FOx{@tFQtW}DpwqpKWC7FE9#5#SH59w<t7GuCYEk6N;&$s95dy4g?una?6XKh^=XJ{Tj3@#T$iZIbe51HR(6s48@!_0lKKIi>?lxxpk+IvrgRYYYVtU+D7a&4UhS8TN@b6*X+!cJkq5X-wPmoY3g{}5~q=kbfi(2zCr6oZc2M_f+=JWHO&Ff*X@ZW^5gpega2&JJI#NmxH~GzN(DU_AJ5I!OR)>pA=?=)UrfuQ~hHn9ZQOFXH3(My;^}y!)&3_R~dp%UR#%$~3Wgsm;DhS1_N4zIS$O>L>S9`%6%u$tc1McJRzhHdcnjF>9xbhfQuB95c$gA0F}^Lz{p_j+U1~5-_0G0`IV1GrnVP0TyK{rWZ^dz*3}6gT4H<I)C9bKwZE^u0QqY8H`^NbJdC%2dr;xa1_&C-mmZP*H0f}kyPnNpn9zgjJ93BSJlrJU#H{cdm21mKCafb|1xFmM<7{OYLz8>W(}XvCV4ZORG#C(N_McK6XqWI)T|tF-GBY-U;jUw^fK)')).decode('utf8'))  # Replaced with compressed JSON by the standalone builder.
_PACK_CODE = re.compile(r"^[a-z]{2,8}(?:-[a-z0-9]{1,8})*$")
_PACK_PLACEHOLDER = re.compile(r"\{[A-Za-z_]\w*\}")
_PACK_HTML_TAG = re.compile(r"<\s*/?\s*[A-Za-z][^>]*>")
_PACK_MAX_BYTES = 2 * 1024 * 1024


def canonical_language_code(value: object) -> str:
    """BCP-47-style matching, accepting the host's underscore and encoding suffix."""
    return str(value or "").strip().lower().replace("_", "-").split(".", 1)[0].split("@", 1)[0]


def validate_language_pack(raw: object, filename: str = "catalog.json") -> dict:
    if not isinstance(raw, dict) or type(raw.get("schema_version")) is not int or raw["schema_version"] != 1:
        raise ValueError("Language pack requires schema_version 1: " + filename)
    if not isinstance(raw.get("code"), str):
        raise ValueError("Language code must be text: " + filename)
    code = canonical_language_code(raw["code"])
    if not _PACK_CODE.fullmatch(code):
        raise ValueError("Invalid language code: " + filename)
    name = raw.get("native_name")
    if (not isinstance(name, str) or not 1 <= len(name.strip()) <= 80
            or _PACK_HTML_TAG.search(name) or any(ord(char) < 32 for char in name)):
        raise ValueError("Invalid native language name: " + filename)
    direction = raw.get("direction", "ltr")
    if direction not in ("ltr", "rtl"):
        raise ValueError("Invalid text direction: " + filename)
    order = raw.get("order", 1000)
    if not isinstance(order, int) or isinstance(order, bool):
        raise ValueError("Invalid language order: " + filename)
    translations = raw.get("translations", {})
    if not isinstance(translations, dict):
        raise ValueError("Translations must be an object: " + filename)
    checked = {}
    for english, translated in translations.items():
        if not isinstance(english, str) or not english.strip() or not isinstance(translated, str) or not translated.strip():
            raise ValueError("Translations must contain nonempty text: " + filename)
        if _PACK_HTML_TAG.search(translated):
            raise ValueError("Translations are plain text, not HTML: " + filename)
        if sorted(_PACK_PLACEHOLDER.findall(english)) != sorted(_PACK_PLACEHOLDER.findall(translated)):
            raise ValueError("Translation placeholders differ: " + filename)
        checked[english] = translated
    return {"schema_version": 1, "code": code, "native_name": name.strip(),
            "direction": direction, "order": order, "translations": checked}


def _language_json_object(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON object key: " + str(key))
        result[key] = value
    return result


def read_language_pack_files(folder: Path, strict: bool = False) -> tuple[dict, list[str]]:
    """Read only immediate JSON files; invalid optional packs cannot disable the UI."""
    found, errors = {}, []
    if not folder.is_dir():
        return found, errors
    for path in sorted(folder.glob("*.json")):
        try:
            path.resolve().relative_to(folder.resolve())
            if path.stat().st_size > _PACK_MAX_BYTES:
                raise ValueError("Language pack exceeds size limit: " + path.name)
            raw = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=_language_json_object)
            pack = validate_language_pack(raw, path.name)
            if pack["code"] in found:
                raise ValueError("Duplicate language code: " + path.name)
            found[pack["code"]] = pack
        except (OSError, ValueError, TypeError, UnicodeError) as exc:
            if strict:
                raise ValueError("Invalid language pack " + path.name + ": " + str(exc)) from exc
            errors.append(path.name + ": " + type(exc).__name__)
    return found, errors


def load_language_packs(folder: str | Path | None = None, *, embedded: dict | None = None,
                        strict: bool = False) -> tuple[dict, tuple[str, ...]]:
    """Bundle data first, then optional local JSON overrides, sorted by metadata."""
    packs, errors = {}, []
    for filename, raw in (embedded if embedded is not None else _BUNDLED_LANGUAGE_PACKS).items():
        try:
            pack = validate_language_pack(raw, str(filename))
            if pack["code"] in packs:
                raise ValueError("Duplicate embedded language code: " + str(filename))
            packs[pack["code"]] = pack
        except (ValueError, TypeError) as exc:
            if strict:
                raise
            errors.append(str(filename) + ": " + type(exc).__name__)
    directory = Path(folder) if folder is not None else Path(__file__).resolve().parent / "locales"
    files, issues = read_language_pack_files(directory, strict=strict)
    errors.extend(issues)
    for code, pack in files.items():
        if code in packs:
            pack = {**pack, "translations": {**packs[code]["translations"], **pack["translations"]}}
        packs[code] = pack
    packs.setdefault("en", {"schema_version": 1, "code": "en", "native_name": "English",
                            "direction": "ltr", "order": 1, "translations": {}})
    return dict(sorted(packs.items(), key=lambda item: (item[1]["order"], item[0]))), tuple(errors)


def resolve_language(value: object, available: object, default: str = "pt") -> str:
    code = canonical_language_code(value)
    if not code:
        return default if default in available else "en"
    candidate = code
    while candidate:
        if candidate in available:
            return candidate
        candidate = candidate.rsplit("-", 1)[0] if "-" in candidate else ""
    return "en"


def language_pack_payload(packs: dict) -> list[dict]:
    """Metadata is used by the UI directly; there is no second locale allowlist."""
    return [{"code": code, "native_name": pack["native_name"], "direction": pack["direction"]}
            for code, pack in packs.items()]

# ===========================================================================
# MODULE: vase_studio.locale_catalog
# ===========================================================================

"""Message adapters for discovered offline JSON language packs.

Catalog text lives in locales/*.json; this module contains only stable English
message identifiers and the public formatting adapters used by UI and controller.
"""
pass  # [bundled] hoisted __future__ import
pass  # [bundled] resolved intra-package import

UI_MESSAGES = {'support_project': 'Support this project',
 'btn_surprise': 'Surprise Me',
 'tab_shape': 'Shape',
 'tab_textures': 'Textures',
 'tab_print': 'Wall & Print',
 'tab_presets': 'Presets',
 'sec_presets': 'Preset Gallery',
 'btn_save_preset': '+ Save',
 'btn_ok': 'Save',
 'cat_all': 'All',
 'cat_organic': 'Organic',
 'cat_geometric': 'Geometric',
 'cat_planter': 'Planters',
 'cat_user': 'Saved',
 'sec_silhouette': 'Silhouette & 2D Curve',
 'mode_sliders': 'Sliders',
 'mode_curve': 'Freeform 2D Curve',
 'btn_to_curve': 'Sliders → Curve',
 'hint_curve_sliders': 'Drag handles directly on the 2D silhouette or fine-tune sliders below.',
 'hint_curve_free': 'Drag knots · Click curve to add knot · Double-click/right-click interior knot '
                    'to remove.',
 'sec_resolution': 'Mesh Resolution',
 'mat_emerald': 'Orca Emerald Silk',
 'mat_terracotta': 'Terracotta Clay',
 'mat_white': 'Matte White Ceramic',
 'mat_copper': 'Copper Bronze',
 'mat_xray': '🔬 X-Ray / Wall (Translucent)',
 'mat_heatmap': 'Overhang Heatmap (°)',
 'vp_xray': '🔬 X-Ray / Wall',
 'vp_calipers': '📏 mm Calipers',
 'vp_heatmap': '🔥 Overhang',
 'vp_wire': '⌗ Wireframe',
 'vp_saucer': '🍽 Saucer',
 'vp_layout_nested': 'Nested',
 'vp_layout_side': 'Side-by-Side',
 'hud_title': 'Printability',
 'hud_wall_floor': 'Wall / Floor',
 'hud_mouth_hole': 'Ø Mouth Bore',
 'hud_dims': 'Dimensions (mm)',
 'hud_overhang': 'Max Overhang',
 'hud_weight': 'Est. Filament',
 'hud_Tris': 'Triangles',
 'leg_outer': 'Outer Wall',
 'leg_inner': 'Cavity & Floor',
 'cam_front': 'Front',
 'cam_top': 'Top',
 'cam_bottom': 'Bottom',
 'cam_fit': 'Fit View',
 'vp_cut': '✂ Cross-Section Cut',
 'vp_cut_y': '✂ Vertical Cut (Profile Y)',
 'vp_cut_z': '💿 Horizontal Z Slice (Plan 5%–100%)',
 'sec_envelope': 'Envelope & Global Twist',
 'sec_textures': 'Combinable Textures',
 'tex_ribbed': 'Ribbed / Fluted',
 'tex_waves': 'Organic Waves',
 'tex_origami': 'Origami Diamond',
 'tex_cellular': 'Cellular / Coral 3D',
 'lbl_ridge_mode': 'Ridged Coral Veins',
 'sec_print_mode': 'Wall & Opening (mm)',
 'mode_hollow': 'True Hollow Vase (mm Wall)',
 'mode_spiral': 'Spiral Mode (1 Line)',
 'lbl_stl_open_hollow': 'Always keep open mouth on .STL export',
 'note_spiral_honest': 'Spiral Mode builds a solid base block whose top is removed by the slicer '
                       '(.3MF). Keep the toggle below checked so .STL exports stay open!',
 'banner_spiral_safe': 'Spiral Mode: solid base block for .3MF (slicer removes top) · .STL '
                       'protected w/ Open Mouth',
 'banner_spiral_closed': 'Warning: Solid Spiral Block — .STL will export CLOSED at top for Spiral '
                         'Slicing!',
 'perim_hint_fmt': '≈ {n} loops of {lw} mm · Bore Ø {id} mm',
 'spiral_floor_fmt': '≈ {mm} mm floor ({n} lay.) · Nozzle {noz}mm (ideal {wmin}–{wmax} mm)',
 'wall_badge_hollow': 'Hollow · {w} mm',
 'wall_badge_spiral': 'Spiral · {w} mm',
 'cal_ext': 'Ø Outer: {v} mm',
 'cal_hole': 'Ø Bore: {v} mm',
 'cal_wall': 'Wall: {v} mm',
 'cal_wall_range': 'Wall: {v} mm ({min}–{max} mm)',
 'cal_floor': 'Bottom: {v} mm',
 'cal_z_slice': '💿 Z Slice = {z} mm ({pct}%)',
 'lbl_2d_wall': 'Wall {v} mm',
 'lbl_2d_floor': 'Bottom {v} mm',
 'lbl_2d_hole': 'Ø Bore {v} mm',
 'lbl_2d_spiral_cap': 'Spiral Cap (.3MF)',
 'lbl_auto_slicer': 'Auto-configure OrcaSlicer on send',
 'lbl_spiral_smooth': 'Smooth Spiral XY Seam',
 'lbl_clamp_overhang': 'Auto-Clamp Overhang Slope',
 'sec_gardening': 'Gardening: Drainage & Saucer',
 'lbl_drainage': 'Bottom Drainage Holes',
 'note_drainage_spiral': 'Smart blind cavities through solid bottom layers: real drainage holes '
                         'without breaking single-contour Spiral Vase!',
 'note_drainage_hollow': 'Watertight cylindrical drainage tunnels straight through the hollow pot '
                         'floor.',
 'lbl_include_saucer': 'Include Matching Saucer',
 'warn_saucer_spiral': 'Vase + Saucer together automatically switch to Open Hollow Mesh on '
                       'send/export.',
 'lbl_saucer_tex': 'Match Vase Texture on Saucer',
 'btn_send_plater': 'Send to OrcaSlicer Plater',
 'btn_exp_3mf': 'Export .3MF',
 'btn_exp_stl': 'Export .STL',
 'poly_circle': 'Smooth Circle',
 'poly_sides_fmt': '{n}-Gon',
 'active_tex_fmt': '{n} active',
 'bed_exceeded': 'Exceeds printer build volume ({bx}×{by}×{bz} mm)!',
 'btn_fit_printer': 'Fit to Printer',
 'printer_sync_tip': 'Click to sync active OrcaSlicer printer',
 'toast_printer_synced': 'Synced active printer: {name} ({dims})',
 'toast_fitted_printer': 'Dimensions fitted to {name} build volume!',
 'status_ok': 'PRINTABLE',
 'status_warn': 'WARNING',
 'status_crit': 'CRITICAL',
 'toast_randomized': 'Generated printable vase design!',
 'toast_preset_saved': 'Preset saved!',
 'toast_converted_curve': 'Converted sliders to PCHIP Freeform Curve!',
 'btn_off': 'Off'}


UI_MESSAGES.update({'tex_geometric': 'Geometric Relief', 'lbl_geometric_pattern': 'Sidewall Pattern', 'pattern_diamond': 'Diamond Facets', 'pattern_leaf_scales': 'Leaf Scales', 'pattern_crater_cells': 'Crater Cells', 'pattern_folded_petals': 'Folded Petals', 'pattern_spiral_bloom': 'Spiral Bloom', 'pattern_ripple': 'Ripple Rings', 'pattern_coral': 'Coral Lattice', 'hint_geometric': 'Relief is part of the wall. Combine layers or disable other textures for a clean pattern.'})

UI_MESSAGES.update({'lbl_ribbon_quality': 'Ribbon Quality', 'quality_draft': 'Draft', 'quality_normal': 'Normal', 'quality_fine': 'Fine', 'quality_adaptive': 'Adaptive', 'hint_ribbons': 'Round hollow cup with closed overlapping ribbons. Check the sliced result. Spiral mode and other textures are unavailable.', 'hint_ribbon_flatten': 'Brings folds closer to the cup without thinning the ribbons. Steep overhangs may remain; check the sliced preview.'})


def discovered_language_packs() -> dict:
    return load_language_packs()[0]


def supported_languages() -> tuple[str, ...]:
    return tuple(discovered_language_packs())


def normalize_language(value: object, default: str = "pt") -> str:
    return resolve_language(value, discovered_language_packs(), default)


def locale_vocabulary() -> dict[str, dict[str, str]]:
    return {code: pack["translations"] for code, pack in discovered_language_packs().items()}


def locale_payload(packs: dict | None = None) -> dict:
    packs = discovered_language_packs() if packs is None else packs
    return {"metadata": language_pack_payload(packs),
            "vocabulary": {code: pack["translations"] for code, pack in packs.items()},
            "messages": UI_MESSAGES}


def translate_text(text: str, language: object) -> str:
    packs = discovered_language_packs()
    code = resolve_language(language, packs)
    return packs[code]["translations"].get(text, text)

# ===========================================================================
# MODULE: vase_studio.geometric_patterns
# ===========================================================================

"""Periodic sidewall reliefs, evaluated identically by NumPy and the offline preview.

Original analytic patterns inspired by the public Vase Maker gallery. No source
from the reference plugin is included. Relief is part of the existing continuous
radial surface, so it does not introduce overlapping decorative solids.
"""
pass  # [bundled] hoisted __future__ import

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import numpy as np

GEOMETRIC_PATTERNS = (
    "diamond", "leaf_scales", "crater_cells", "folded_petals",
    "spiral_bloom", "ripple", "coral",
)

GEOMETRIC_DEFAULTS = {
    "enabled": False, "pattern": "leaf_scales", "depth_mm": 3.0,
    "cells_around": 14, "cells_vertical": 10, "twist_deg": 0.0,
    "phase_deg": 0.0, "strength_bottom": 1.0,
    "strength_middle": 1.0, "strength_top": 1.0,
    "ribbon_width_mm": 34.0, "ribbon_thickness_mm": 1.2,
    "ribbon_curl_deg": 382.0, "ribbon_overlap_mm": 1.4,
    "ribbon_flatten_pct": 0.0,
    "ribbon_stretch_pct": 8.0, "ribbon_stagger": 0.5,
    "ribbon_quality": "fine",
    "ribbon_nozzle_mm": 0.4,
}


def geometric_displacement(z_norm: np.ndarray, theta: np.ndarray, p: dict) -> np.ndarray:
    """Return bounded radial relief in mm; angular seam is exactly periodic.

    Staggered cells are evaluated in three neighboring rows. Their compact
    support fades to zero before the row leaves the window, avoiding the steps
    caused by directly switching a row's angular phase at integer heights.
    """
    import numpy as np

    if p["pattern"] == "folded_petals":
        return np.zeros(np.broadcast_shapes(z_norm.shape, theta.shape), dtype=np.float64)

    u = (theta + np.deg2rad(p["twist_deg"]) * z_norm + np.deg2rad(p["phase_deg"])) * p["cells_around"] / (2 * np.pi)
    v = z_norm * p["cells_vertical"]
    pattern = p["pattern"]
    if pattern == "ripple":
        relief = np.sin(2 * np.pi * v + 0.35 * np.sin(2 * np.pi * u))
    elif pattern == "spiral_bloom":
        relief = (np.cos(2 * np.pi * (u + v)) + 0.3 * np.cos(2 * np.pi * (u - v))) / 1.3
    elif pattern == "coral":
        a = np.sin(2 * np.pi * u + 0.9 * np.sin(2 * np.pi * v))
        b = np.sin(2 * np.pi * v + 0.9 * np.sin(2 * np.pi * u))
        relief = 1 - 2 * np.abs(a * b)
    else:
        relief = np.zeros(np.broadcast_shapes(u.shape, v.shape), dtype=np.float64)
        center_row = np.floor(v)
        for offset in (-1, 0, 1):
            row = center_row + offset
            x = np.mod(u - np.mod(row, 2) * 0.5 + 0.5, 1) - 0.5
            y = v - row
            if pattern == "diamond":
                cell = np.maximum(0, 1 - 2 * np.abs(x) - np.abs(y) / 0.6)
            else:
                q = (x / 0.48) ** 2 + (y / 0.62) ** 2
                support = np.maximum(0, 1 - q)
                if pattern == "crater_cells":
                    # A recessed basin surrounded by a raised, continuous lip.
                    cell = support ** 2 * (5 * q - 1)
                elif pattern == "folded_petals":
                    cell = support * (0.25 + 1.5 * np.abs(x)) * (0.75 + 0.25 * y / 0.62)
                else:  # leaf_scales: a pointed overlapping lens with central vein
                    cell = support ** 2 * (1 - 0.45 * np.abs(x) / 0.48) * (0.7 + 0.3 * y / 0.62)
            relief += cell
        relief = np.clip(relief, -1, 1)
    # C1 interpolation at the middle zone; endpoints keep their exact strengths.
    t = np.clip(np.where(z_norm < 0.5, z_norm * 2, (z_norm - 0.5) * 2), 0, 1)
    t = t * t * (3 - 2 * t)
    low = np.where(z_norm < 0.5, p["strength_bottom"], p["strength_middle"])
    high = np.where(z_norm < 0.5, p["strength_middle"], p["strength_top"])
    return relief * p["depth_mm"] * (low + (high - low) * t)


# Kept next to the NumPy evaluator so parity tests can exercise the production
# browser function directly, including fractional coordinates and angular seam.
GEOMETRIC_JS = r"""
  function geometricDisplacement(zNorm, theta, p) {
    if (p.pattern === "folded_petals") return 0;
    const u = (theta + p.twist_deg * Math.PI / 180 * zNorm + p.phase_deg * Math.PI / 180) * p.cells_around / (2 * Math.PI);
    const v = zNorm * p.cells_vertical;
    let relief = 0;
    if (p.pattern === "ripple") {
      relief = Math.sin(2 * Math.PI * v + 0.35 * Math.sin(2 * Math.PI * u));
    } else if (p.pattern === "spiral_bloom") {
      relief = (Math.cos(2 * Math.PI * (u + v)) + 0.3 * Math.cos(2 * Math.PI * (u - v))) / 1.3;
    } else if (p.pattern === "coral") {
      const a = Math.sin(2 * Math.PI * u + 0.9 * Math.sin(2 * Math.PI * v));
      const b = Math.sin(2 * Math.PI * v + 0.9 * Math.sin(2 * Math.PI * u));
      relief = 1 - 2 * Math.abs(a * b);
    } else {
      const centerRow = Math.floor(v);
      for (let offset = -1; offset <= 1; offset++) {
        const row = centerRow + offset;
        const rowParity = ((row % 2) + 2) % 2;
        const rawX = u - rowParity * 0.5 + 0.5;
        const x = rawX - Math.floor(rawX) - 0.5;
        const y = v - row;
        let cell;
        if (p.pattern === "diamond") {
          cell = Math.max(0, 1 - 2 * Math.abs(x) - Math.abs(y) / 0.6);
        } else {
          const q = (x / 0.48) ** 2 + (y / 0.62) ** 2;
          const support = Math.max(0, 1 - q);
          if (p.pattern === "crater_cells") cell = support ** 2 * (5 * q - 1);
          else if (p.pattern === "folded_petals") cell = support * (0.25 + 1.5 * Math.abs(x)) * (0.75 + 0.25 * y / 0.62);
          else cell = support ** 2 * (1 - 0.45 * Math.abs(x) / 0.48) * (0.7 + 0.3 * y / 0.62);
        }
        relief += cell;
      }
      relief = Math.max(-1, Math.min(1, relief));
    }
    let t = Math.max(0, Math.min(1, zNorm < 0.5 ? zNorm * 2 : (zNorm - 0.5) * 2));
    t = t * t * (3 - 2 * t);
    const low = zNorm < 0.5 ? p.strength_bottom : p.strength_middle;
    const high = zNorm < 0.5 ? p.strength_middle : p.strength_top;
    return relief * p.depth_mm * (low + (high - low) * t);
  }
"""

# ===========================================================================
# MODULE: vase_studio.schema
# ===========================================================================

"""Unified parameter schema and validation for Orca Vase Studio."""

pass  # [bundled] hoisted __future__ import

import copy
import math
from typing import Any
pass  # [bundled] resolved intra-package import

SCHEMA_VERSION = "1.0"

DEFAULT_PARAMS: dict[str, Any] = {
    "name": "Ondas Organicas",
    "height_mm": 160.0,              # [30.0, 500.0]
    "base_diameter_mm": 76.0,        # [20.0, 450.0]
    "belly_diameter_mm": 110.0,      # [20.0, 450.0]
    "belly_height_ratio": 0.34,      # [0.08, 0.85]
    "waist_diameter_mm": 68.0,       # [16.0, 450.0]
    "waist_height_ratio": 0.68,      # [0.15, 0.92]
    "neck_diameter_mm": 82.0,        # [16.0, 450.0]
    "lip_flare_mm": 4.0,             # [-15.0, 25.0] extra radius added smoothly over top 8% (z_norm 0.92..1.0)
    "lip_bevel_mm": 1.0,             # [0.0, 4.0] subtle top rim rounding/bevel
    "polygon_sides": 0,              # 0 = smooth circle; 3..24 = polygonal cross-section
    "polygon_roundness": 0.35,       # [0.0, 1.0] blends polygon radius toward circle (1.0 = pure circle)
    "use_custom_profile": False,     # bool: when True, base silhouette comes from profile_points instead of base/belly/waist/neck
    "profile_points": [              # list of [z_norm (0..1), radius_mm (8..225)], >= 2 points, endpoints clamped to z=0.0 and z=1.0
        [0.0, 38.0],
        [0.34, 55.0],
        [0.68, 34.0],
        [0.92, 41.0],
        [1.0, 45.0],
    ],
    "resolution_angular": 240,       # [64, 360]
    "resolution_vertical": 220,      # [60, 400]

    # Global texture envelope & helical twist
    "bottom_fade_mm": 8.0,           # [0.0, 60.0] smoothstep 0->1 from z=0 to z=bottom_fade_mm (flat bed adhesion!)
    "top_fade_mm": 6.0,              # [0.0, 60.0] smoothstep 1->0 from z=(H - top_fade_mm) to z=H
    "global_twist_deg": 0.0,         # [-720.0, 720.0]

    # Combinable Surface Texture Layers (summed radial displacement in mm)
    "textures": {
        "geometric": copy.deepcopy(GEOMETRIC_DEFAULTS),
        "ribbed": {
            "enabled": False,
            "depth_mm": 2.6,         # [-15.0, 15.0]
            "count": 32,             # [3, 180] circumferential rib count (density)
            "duty_cycle": 0.50,      # [0.10, 0.90] width of rib vs flat spacing gap
            "sharpness": 0.35,       # [0.0, 1.0] 0=smooth cosine, 0.5=rounded flute, 1.0=sharp triangular/chiseled
            "twist_deg": 60.0,       # [-720.0, 720.0]
            "phase_deg": 0.0,        # [0.0, 360.0]
        },
        "waves": {
            "enabled": True,
            "depth_mm": 3.0,         # [-15.0, 15.0]
            "vertical_wavelength_mm": 26.0,  # [4.0, 120.0] vertical wave spacing in mm
            "angular_lobes": 6,      # [0, 48] circumferential wave count
            "interference_mix": 0.45,  # [0.0, 1.0] mix of counter-helical wave creating organic woven/ripple pockets
            "wave_skew": 0.0,        # [-0.8, 0.8]
            "phase_deg": 0.0,        # [0.0, 360.0]
        },
        "origami": {
            "enabled": False,
            "depth_mm": 3.2,         # [-15.0, 15.0]
            "cells_around": 12,      # [3, 60] horizontal diamond density
            "cells_vertical": 8,     # [2, 50] vertical diamond tiers
            "crease_sharpness": 0.75,  # [0.0, 1.0]
            "stagger": 0.50,         # [0.0, 1.0]
        },
        "cellular": {
            "enabled": False,
            "depth_mm": 2.4,         # [-12.0, 12.0]
            "scale_angular": 8,      # [2, 40] cells around circumference
            "scale_vertical_mm": 22.0,  # [5.0, 100.0] vertical cell spacing in mm
            "ridge_mode": True,      # bool: True = ridged coral/stone veins, False = smooth organic billows
            "octaves": 2,            # [1, 4]
            "seed": 42,              # [1, 99999]
        },
    },

    # Printability & Wall Structure
    "print_mode": "shelled_hollow",  # "shelled_hollow" | "spiral_vase"
    "stl_always_open_hollow": True,  # keep open mouth when exporting .stl even if spiral_vase is selected
    "auto_configure_slicer": True,
    "spiral_line_width_mm": 0.65,    # [0.40, 1.20]
    "spiral_bottom_layers": 5,       # [2, 15]
    "spiral_smooth": True,
    "wall_thickness_mm": 2.4,        # [0.8, 25.0] used when print_mode == "shelled_hollow"
    "bottom_thickness_mm": 3.2,      # [1.0, 25.0] used when print_mode == "shelled_hollow"
    "auto_clamp_overhang": False,
    "max_safe_overhang_deg": 48.0,   # [35.0, 65.0]

    # Gardening: Drainage & Matching Saucer
    "drainage": {
        "enabled": False,
        "hole_count": 4,             # [1, 9]
        "hole_diameter_mm": 8.0,     # [3.0, 20.0]
        "ring_radius_ratio": 0.48,   # [0.0, 0.68]
    },
    "saucer": {
        "clearance_mm": 8.0,         # [3.0, 25.0]
        "rim_height_mm": 22.0,       # [10.0, 60.0]
        "wall_thickness_mm": 2.4,    # [1.2, 5.0]
        "floor_thickness_mm": 2.6,   # [1.2, 6.0]
        "inner_ribs_height_mm": 2.0, # [0.0, 6.0] raised drainage ribs inside saucer floor
        "match_vase_texture": True,
    },
}


def _to_float(val: Any, default: float, lo: float, hi: float) -> float:
    if isinstance(val, bool):
        return default
    try:
        f = float(val)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(f):
        return default
    return max(lo, min(hi, f))


def _to_int(val: Any, default: int, lo: int, hi: int) -> int:
    if isinstance(val, bool):
        return default
    try:
        f = float(val)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(f):
        return default
    i = int(round(f))
    return max(lo, min(hi, i))


def _to_bool(val: Any, default: bool) -> bool:
    if isinstance(val, bool):
        return val
    if isinstance(val, (int, float)):
        if math.isfinite(val):
            return bool(val)
        return default
    if isinstance(val, str):
        s = val.strip().lower()
        if s in ("true", "1", "yes", "on"):
            return True
        if s in ("false", "0", "no", "off", ""):
            return False
    return default


def _normalize_profile_points(raw_pts: Any) -> list[list[float]]:
    default_pts = copy.deepcopy(DEFAULT_PARAMS["profile_points"])
    if not isinstance(raw_pts, (list, tuple)) or len(raw_pts) < 2:
        return default_pts

    parsed: list[list[float]] = []
    for item in raw_pts:
        z_raw: Any = None
        r_raw: Any = None
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            z_raw, r_raw = item[0], item[1]
        elif isinstance(item, dict):
            z_raw = item.get("z", item.get("z_norm"))
            r_raw = item.get("r", item.get("radius_mm", item.get("radius")))
        else:
            continue

        z_val = _to_float(z_raw, -1.0, 0.0, 1.0)
        r_val = _to_float(r_raw, -1.0, 8.0, 225.0)
        if z_raw is None or r_raw is None:
            continue
        try:
            zf = float(z_raw)
            rf = float(r_raw)
            if not (math.isfinite(zf) and math.isfinite(rf)):
                continue
        except (TypeError, ValueError):
            continue
        parsed.append([max(0.0, min(1.0, zf)), max(8.0, min(225.0, rf))])

    if len(parsed) < 2:
        return default_pts

    parsed.sort(key=lambda p: p[0])
    parsed[0][0] = 0.0
    parsed[-1][0] = 1.0

    # Deduplicate near-identical z_norm knots so PCHIP never divides by zero
    cleaned: list[list[float]] = [parsed[0]]
    for pt in parsed[1:]:
        if pt[0] - cleaned[-1][0] < 1e-4:
            if pt[0] >= 1.0:
                cleaned[-1] = [1.0, pt[1]]
            else:
                cleaned[-1][1] = 0.5 * (cleaned[-1][1] + pt[1])
        else:
            cleaned.append(pt)

    if len(cleaned) < 2:
        return default_pts
    cleaned[0][0] = 0.0
    cleaned[-1][0] = 1.0
    return cleaned


def _deep_merge_dict(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    for k, v in override.items():
        if k in base and isinstance(base[k], dict) and isinstance(v, dict):
            _deep_merge_dict(base[k], v)
        elif k in base:
            base[k] = v
    return base


def normalize_params(raw: dict[str, Any] | None) -> dict[str, Any]:
    """Deep-copy DEFAULT_PARAMS, merge raw recursively, coerce types, and clamp bounds."""
    out = copy.deepcopy(DEFAULT_PARAMS)
    if isinstance(raw, dict):
        _deep_merge_dict(out, raw)

    # Top-level string & mode fields
    raw_name = out.get("name")
    if isinstance(raw_name, str) and raw_name.strip():
        out["name"] = raw_name.strip()[:120]
    else:
        out["name"] = DEFAULT_PARAMS["name"]

    d = DEFAULT_PARAMS
    out["height_mm"] = _to_float(out["height_mm"], d["height_mm"], 30.0, 500.0)
    out["base_diameter_mm"] = _to_float(out["base_diameter_mm"], d["base_diameter_mm"], 20.0, 450.0)
    out["belly_diameter_mm"] = _to_float(out["belly_diameter_mm"], d["belly_diameter_mm"], 20.0, 450.0)
    out["belly_height_ratio"] = _to_float(out["belly_height_ratio"], d["belly_height_ratio"], 0.08, 0.85)
    out["waist_diameter_mm"] = _to_float(out["waist_diameter_mm"], d["waist_diameter_mm"], 16.0, 450.0)
    out["waist_height_ratio"] = _to_float(out["waist_height_ratio"], d["waist_height_ratio"], 0.15, 0.92)
    out["neck_diameter_mm"] = _to_float(out["neck_diameter_mm"], d["neck_diameter_mm"], 16.0, 450.0)
    out["lip_flare_mm"] = _to_float(out["lip_flare_mm"], d["lip_flare_mm"], -15.0, 25.0)
    out["lip_bevel_mm"] = _to_float(out["lip_bevel_mm"], d["lip_bevel_mm"], 0.0, 4.0)

    poly_sides = _to_int(out["polygon_sides"], d["polygon_sides"], 0, 24)
    out["polygon_sides"] = 0 if poly_sides < 3 else poly_sides
    out["polygon_roundness"] = _to_float(out["polygon_roundness"], d["polygon_roundness"], 0.0, 1.0)

    out["use_custom_profile"] = _to_bool(out["use_custom_profile"], d["use_custom_profile"])
    out["profile_points"] = _normalize_profile_points(out.get("profile_points"))

    out["resolution_angular"] = _to_int(out["resolution_angular"], d["resolution_angular"], 64, 360)
    out["resolution_vertical"] = _to_int(out["resolution_vertical"], d["resolution_vertical"], 60, 400)

    out["bottom_fade_mm"] = _to_float(out["bottom_fade_mm"], d["bottom_fade_mm"], 0.0, 60.0)
    out["top_fade_mm"] = _to_float(out["top_fade_mm"], d["top_fade_mm"], 0.0, 60.0)
    out["global_twist_deg"] = _to_float(out["global_twist_deg"], d["global_twist_deg"], -720.0, 720.0)

    # Textures
    tex = out["textures"]
    dt = d["textures"]

    rib = tex["ribbed"]
    d_rib = dt["ribbed"]
    rib["enabled"] = _to_bool(rib["enabled"], d_rib["enabled"])
    rib["depth_mm"] = _to_float(rib["depth_mm"], d_rib["depth_mm"], -15.0, 15.0)
    rib["count"] = _to_int(rib["count"], d_rib["count"], 3, 180)
    rib["duty_cycle"] = _to_float(rib["duty_cycle"], d_rib["duty_cycle"], 0.10, 0.90)
    rib["sharpness"] = _to_float(rib["sharpness"], d_rib["sharpness"], 0.0, 1.0)
    rib["twist_deg"] = _to_float(rib["twist_deg"], d_rib["twist_deg"], -720.0, 720.0)
    rib["phase_deg"] = _to_float(rib["phase_deg"], d_rib["phase_deg"], 0.0, 360.0)

    wav = tex["waves"]
    d_wav = dt["waves"]
    wav["enabled"] = _to_bool(wav["enabled"], d_wav["enabled"])
    wav["depth_mm"] = _to_float(wav["depth_mm"], d_wav["depth_mm"], -15.0, 15.0)
    wav["vertical_wavelength_mm"] = _to_float(wav["vertical_wavelength_mm"], d_wav["vertical_wavelength_mm"], 4.0, 120.0)
    wav["angular_lobes"] = _to_int(wav["angular_lobes"], d_wav["angular_lobes"], 0, 48)
    wav["interference_mix"] = _to_float(wav["interference_mix"], d_wav["interference_mix"], 0.0, 1.0)
    wav["wave_skew"] = _to_float(wav["wave_skew"], d_wav["wave_skew"], -0.8, 0.8)
    wav["phase_deg"] = _to_float(wav["phase_deg"], d_wav["phase_deg"], 0.0, 360.0)

    ori = tex["origami"]
    d_ori = dt["origami"]
    ori["enabled"] = _to_bool(ori["enabled"], d_ori["enabled"])
    ori["depth_mm"] = _to_float(ori["depth_mm"], d_ori["depth_mm"], -15.0, 15.0)
    ori["cells_around"] = _to_int(ori["cells_around"], d_ori["cells_around"], 3, 60)
    ori["cells_vertical"] = _to_int(ori["cells_vertical"], d_ori["cells_vertical"], 2, 50)
    ori["crease_sharpness"] = _to_float(ori["crease_sharpness"], d_ori["crease_sharpness"], 0.0, 1.0)
    ori["stagger"] = _to_float(ori["stagger"], d_ori["stagger"], 0.0, 1.0)

    cel = tex["cellular"]
    d_cel = dt["cellular"]
    cel["enabled"] = _to_bool(cel["enabled"], d_cel["enabled"])
    cel["depth_mm"] = _to_float(cel["depth_mm"], d_cel["depth_mm"], -12.0, 12.0)
    cel["scale_angular"] = _to_int(cel["scale_angular"], d_cel["scale_angular"], 2, 40)
    cel["scale_vertical_mm"] = _to_float(cel["scale_vertical_mm"], d_cel["scale_vertical_mm"], 5.0, 100.0)
    cel["ridge_mode"] = _to_bool(cel["ridge_mode"], d_cel["ridge_mode"])
    cel["octaves"] = _to_int(cel["octaves"], d_cel["octaves"], 1, 4)
    cel["seed"] = _to_int(cel["seed"], d_cel["seed"], 1, 99999)

    # Printability & Wall Structure
    pm = str(out.get("print_mode", d["print_mode"])).strip().lower()
    out["print_mode"] = pm if pm in ("spiral_vase", "shelled_hollow") else d["print_mode"]
    out["stl_always_open_hollow"] = _to_bool(out["stl_always_open_hollow"], d["stl_always_open_hollow"])
    out["auto_configure_slicer"] = _to_bool(out["auto_configure_slicer"], d["auto_configure_slicer"])
    out["spiral_line_width_mm"] = _to_float(out["spiral_line_width_mm"], d["spiral_line_width_mm"], 0.40, 1.20)
    out["spiral_bottom_layers"] = _to_int(out["spiral_bottom_layers"], d["spiral_bottom_layers"], 2, 15)
    out["spiral_smooth"] = _to_bool(out["spiral_smooth"], d["spiral_smooth"])
    out["wall_thickness_mm"] = _to_float(out["wall_thickness_mm"], d["wall_thickness_mm"], 0.8, 25.0)
    out["bottom_thickness_mm"] = _to_float(out["bottom_thickness_mm"], d["bottom_thickness_mm"], 1.0, 25.0)
    out["auto_clamp_overhang"] = _to_bool(out["auto_clamp_overhang"], d["auto_clamp_overhang"])
    out["max_safe_overhang_deg"] = _to_float(out["max_safe_overhang_deg"], d["max_safe_overhang_deg"], 35.0, 65.0)

    geo = tex["geometric"]
    geo["enabled"] = _to_bool(geo["enabled"], False)
    if geo["pattern"] not in GEOMETRIC_PATTERNS:
        geo["pattern"] = GEOMETRIC_DEFAULTS["pattern"]
    geo["depth_mm"] = _to_float(geo["depth_mm"], 3.0, -8.0, 8.0)
    geo["cells_around"] = _to_int(geo["cells_around"], 14, 3, 36)
    geo["cells_vertical"] = _to_int(geo["cells_vertical"], 10, 2, 24)
    geo["twist_deg"] = _to_float(geo["twist_deg"], 0.0, -720.0, 720.0)
    geo["phase_deg"] = _to_float(geo["phase_deg"], 0.0, 0.0, 360.0)
    for zone in ("bottom", "middle", "top"):
        key = "strength_" + zone
        geo[key] = _to_float(geo[key], 1.0, 0.0, 2.0)
    for key, low, high in (("ribbon_width_mm", 8, 80), ("ribbon_thickness_mm", 0.4, 4),
                          ("ribbon_curl_deg", 180, 430), ("ribbon_overlap_mm", 0, 4),
                          ("ribbon_stretch_pct", 0, 25), ("ribbon_stagger", 0, 1),
                          ("ribbon_nozzle_mm", 0.2, 1.2), ("ribbon_flatten_pct", 0, 60)):
        geo[key] = _to_float(geo[key], GEOMETRIC_DEFAULTS[key], low, high)
    if geo["ribbon_quality"] not in ("draft", "normal", "fine", "adaptive"):
        geo["ribbon_quality"] = "fine"
    if geo["enabled"] and geo["pattern"] == "folded_petals":
        out["print_mode"] = "shelled_hollow"
        out["polygon_sides"] = 0
        for layer in ("ribbed", "waves", "origami", "cellular"):
            tex[layer]["enabled"] = False

    # Drainage
    dr = out["drainage"]
    d_dr = d["drainage"]
    dr["enabled"] = _to_bool(dr["enabled"], d_dr["enabled"])
    dr["hole_count"] = _to_int(dr["hole_count"], d_dr["hole_count"], 1, 9)
    dr["hole_diameter_mm"] = _to_float(dr["hole_diameter_mm"], d_dr["hole_diameter_mm"], 3.0, 20.0)
    dr["ring_radius_ratio"] = _to_float(dr["ring_radius_ratio"], d_dr["ring_radius_ratio"], 0.0, 0.68)

    # Saucer
    sc = out["saucer"]
    d_sc = d["saucer"]
    sc["clearance_mm"] = _to_float(sc["clearance_mm"], d_sc["clearance_mm"], 3.0, 25.0)
    sc["rim_height_mm"] = _to_float(sc["rim_height_mm"], d_sc["rim_height_mm"], 10.0, 60.0)
    sc["wall_thickness_mm"] = _to_float(sc["wall_thickness_mm"], d_sc["wall_thickness_mm"], 1.2, 5.0)
    sc["floor_thickness_mm"] = _to_float(sc["floor_thickness_mm"], d_sc["floor_thickness_mm"], 1.2, 6.0)
    sc["inner_ribs_height_mm"] = _to_float(sc["inner_ribs_height_mm"], d_sc["inner_ribs_height_mm"], 0.0, 6.0)
    sc["match_vase_texture"] = _to_bool(sc["match_vase_texture"], d_sc["match_vase_texture"])

    return out

# ===========================================================================
# MODULE: vase_studio.ribbon_geometry
# ===========================================================================

"""Curled ribbon surfaces adapted from Vase Maker 0.8.19 (MIT).

Copyright (c) 2026 Dante x, original ribbon construction.
Copyright (c) 2026 Orca Vase Studio, vectorized and browser implementations.
SPDX-License-Identifier: MIT

Source: https://cloud.orcaslicer.com/p/3e9de58df37d
The cup and ribbons are separately closed solids, as in the reference. This
module does not claim to Boolean-union intersecting surfaces.

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""
pass  # [bundled] hoisted __future__ import

import math


def ribbon_plan(params: dict, interactive: bool = False) -> dict:
    g = params["textures"]["geometric"]
    quality = "draft" if interactive else g["ribbon_quality"]
    dz, row_factor, width_steps = {
        "draft": (1.5, 8, 16), "normal": (0.55, 16, 24),
        "fine": (0.28, 28, 36), "adaptive": (0.6, 14, 22),
    }[quality]
    if quality == "adaptive":
        nozzle = g["ribbon_nozzle_mm"]
        dz = max(0.55, nozzle * 1.5)
        width_steps = min(28, max(12, math.ceil(g["ribbon_width_mm"] / max(1.6, nozzle * 4))))
    nz = min(1200, max(g["cells_vertical"] * row_factor, math.ceil(params["height_mm"] / dz)))
    vertices_per_ribbon = 2 * (width_steps + 1) * (nz + 1)
    triangles_per_ribbon = 4 * width_steps * nz + 4 * nz + 4 * width_steps
    count = g["cells_around"]
    return {"nz": nz, "nu": width_steps, "count": count,
            "vertices": count * vertices_per_ribbon,
            "triangles": count * triangles_per_ribbon}


def ribbon_triangles(nz: int, nu: int):
    """Oriented, closed boundary of one thick rectangular parametric strip."""
    import numpy as np

    grid = np.arange((nz + 1) * (nu + 1), dtype=np.int32).reshape(nz + 1, nu + 1)
    back = grid.size
    a, b, c, d = grid[:-1, :-1], grid[:-1, 1:], grid[1:, 1:], grid[1:, :-1]
    chunks = [np.stack((a, b, c), -1).reshape(-1, 3), np.stack((a, c, d), -1).reshape(-1, 3),
              np.stack((a + back, d + back, c + back), -1).reshape(-1, 3),
              np.stack((a + back, c + back, b + back), -1).reshape(-1, 3)]
    # Traverse the perimeter in the front surface's CCW parameter order.
    loop = np.concatenate((grid[0, :], grid[1:, -1], grid[-1, -2::-1], grid[-2:0:-1, 0]))
    nxt = np.roll(loop, -1)
    chunks += [np.column_stack((loop, loop + back, nxt + back)),
               np.column_stack((loop, nxt + back, nxt))]
    return np.concatenate(chunks)


def build_ribbon_mesh(params: dict, profile_radii, interactive: bool = False):
    """Vectorize the reference's midpoint/normal/offset construction per ribbon."""
    import numpy as np

    g = params["textures"]["geometric"]
    plan = ribbon_plan(params, interactive)
    nz, nu, count = plan["nz"], plan["nu"], plan["count"]
    radii = np.asarray(profile_radii, dtype=np.float64)
    if radii.shape != (nz + 1,):
        raise ValueError("Ribbon profile sampling does not match the mesh plan")
    t = np.linspace(0, 1, nz + 1)[:, None]
    q = np.linspace(0, 1, nu + 1)[None, :]
    strength = np.where(t <= 0.5,
        g["strength_bottom"] + (g["strength_middle"] - g["strength_bottom"]) * 2 * t,
        g["strength_middle"] + (g["strength_top"] - g["strength_middle"]) * 2 * (t - 0.5))
    twist = math.radians(g["twist_deg"] + params["global_twist_deg"])
    phase = math.radians(g["phase_deg"])
    vertices = []
    triangles = []
    strip_tris = ribbon_triangles(nz, nu)
    vertex_offset = 0
    for strip in range(count):
        row_phase = 2 * math.pi * g["ribbon_stagger"] * (strip % 2)
        blend = 0.5 + 0.5 * np.cos(2 * math.pi * g["cells_vertical"] * t + row_phase)
        blend = blend * blend * (3 - 2 * blend) * np.clip(strength, 0, 1.5)
        sweep = math.radians(32) + (math.radians(g["ribbon_curl_deg"]) - math.radians(32)) * blend
        arc_length = g["ribbon_width_mm"] * (1 + g["ribbon_stretch_pct"] / 100 * blend)
        base_radius = arc_length / sweep
        theta = (q - 0.5) * sweep
        local_radius = base_radius + g["ribbon_overlap_mm"] * blend * (0.5 - q)
        tangent = local_radius * np.sin(theta)
        radial = base_radius - local_radius * np.cos(theta)
        radial += 0.35 * g["ribbon_overlap_mm"] * blend * np.tanh((0.5 - q) * 7) * np.abs(2 * q - 1) ** 1.8
        center = 2 * math.pi * strip / count + twist * t + phase
        radius = radii[:, None] + radial
        if g.get("ribbon_flatten_pct", 0) > 0:
            # Compress distance from the actual cylindrical profile, including
            # tangential reach. Offset the skins afterwards to retain thickness.
            rho = np.hypot(radius, tangent)
            target = radii[:, None] + (rho - radii[:, None]) * (1 - g["ribbon_flatten_pct"] / 100)
            scale = target / rho
            radius = radius * scale
            tangent = tangent * scale
        mid = np.stack((radius * np.cos(center) - tangent * np.sin(center),
                        radius * np.sin(center) + tangent * np.cos(center),
                        np.broadcast_to(t * params["height_mm"], radius.shape)), axis=-1)
        # Centered differences match the reference's endpoint-aware tangents.
        tu = np.concatenate((mid[:, 1:2] - mid[:, :1], mid[:, 2:] - mid[:, :-2], mid[:, -1:] - mid[:, -2:-1]), axis=1)
        tz = np.concatenate((mid[1:2] - mid[:1], mid[2:] - mid[:-2], mid[-1:] - mid[-2:-1]), axis=0)
        normals = np.cross(tu, tz)
        lengths = np.linalg.norm(normals, axis=-1, keepdims=True)
        if np.any(lengths < 1e-10):
            raise ValueError("Ribbon surface has a collapsed tangent; adjust width, curl or overlap")
        normals /= lengths
        edge = np.clip(np.minimum(q, 1 - q) / 0.12, 0, 1)
        edge = edge * edge * (3 - 2 * edge)
        thickness = g["ribbon_thickness_mm"] / (1 + g["ribbon_stretch_pct"] / 100 * blend)
        thickness = thickness * (0.35 + 0.65 * edge)
        front = mid + normals * thickness[..., None] * 0.5
        back = mid - normals * thickness[..., None] * 0.5
        for face in (front, back):
            np.clip(face[:, :, 2], 0, params["height_mm"], out=face[:, :, 2])
            face[0, :, 2] = 0
            face[-1, :, 2] = params["height_mm"]
        if g.get("ribbon_flatten_pct", 0) > 0:
            tangent_edges = np.diff(mid, axis=1)
            for face in (front, back):
                if np.any(np.sum(np.diff(face, axis=1) * tangent_edges, axis=-1) < -1e-10):
                    raise ValueError("Flattening pinches a ribbon fold. Reduce flattening or thickness, or increase ribbon width.")
        verts = np.concatenate((front.reshape(-1, 3), back.reshape(-1, 3)))
        vertices.append(verts)
        triangles.append(strip_tris + vertex_offset)
        vertex_offset += len(verts)
    return np.concatenate(vertices), np.concatenate(triangles)


RIBBON_JS = r"""
  function ribbonPlan(p, interactive) {
    const g=p.textures.geometric;
    const nozzle=g.ribbon_nozzle_mm;
    const spec={draft:[1.5,8,16],normal:[0.55,16,24],fine:[0.28,28,36],adaptive:[Math.max(0.55,nozzle*1.5),14,Math.min(28,Math.max(12,Math.ceil(g.ribbon_width_mm/Math.max(1.6,nozzle*4))))]}[interactive?'draft':g.ribbon_quality];
    const nz=Math.min(1200,Math.max(g.cells_vertical*spec[1],Math.ceil(p.height_mm/spec[0]))),nu=spec[2],count=g.cells_around;
    return {nz,nu,count,vertices:count*2*(nu+1)*(nz+1),triangles:count*(4*nu*nz+4*nz+4*nu)};
  }
  function buildRibbonMesh(p, profileRadii, interactive) {
    const g=p.textures.geometric,plan=ribbonPlan(p,interactive),{nz,nu,count}=plan;
    const positions=new Float32Array(plan.vertices*3),indices=new Uint32Array(plan.triangles*3);
    const normals=new Float32Array(positions.length),overhangs=new Float32Array(plan.vertices);
    const parts=new Float32Array(plan.vertices),roles=new Float32Array(plan.vertices);
    const perSide=(nz+1)*(nu+1),perStrip=2*perSide;
    let ti=0;
    const tri=(a,b,c)=>{indices[ti++]=a;indices[ti++]=b;indices[ti++]=c;};
    for(let strip=0;strip<count;strip++) {
      const mid=new Float64Array(perSide*3),thickness=new Float64Array(perSide);
      for(let iz=0;iz<=nz;iz++) {
        const t=iz/nz,strength=t<=0.5?g.strength_bottom+(g.strength_middle-g.strength_bottom)*2*t:g.strength_middle+(g.strength_top-g.strength_middle)*2*(t-0.5);
        let blend=0.5+0.5*Math.cos(2*Math.PI*g.cells_vertical*t+2*Math.PI*g.ribbon_stagger*(strip%2));
        blend=blend*blend*(3-2*blend)*Math.max(0,Math.min(1.5,strength));
        const sweep=32*Math.PI/180+(g.ribbon_curl_deg-32)*Math.PI/180*blend;
        const baseRadius=g.ribbon_width_mm*(1+g.ribbon_stretch_pct/100*blend)/sweep;
        const center=2*Math.PI*strip/count+(g.twist_deg+p.global_twist_deg)*Math.PI/180*t+g.phase_deg*Math.PI/180;
        const cc=Math.cos(center),ss=Math.sin(center);
        for(let iu=0;iu<=nu;iu++) {
          const q=iu/nu,theta=(q-0.5)*sweep,localRadius=baseRadius+g.ribbon_overlap_mm*blend*(0.5-q);
          let tangent=localRadius*Math.sin(theta);
          let radial=baseRadius-localRadius*Math.cos(theta);
          radial+=0.35*g.ribbon_overlap_mm*blend*Math.tanh((0.5-q)*7)*Math.abs(2*q-1)**1.8;
          let radius=profileRadii[iz]+radial;
          if((g.ribbon_flatten_pct||0)>0) {
            const rho=Math.hypot(radius,tangent),target=profileRadii[iz]+(rho-profileRadii[iz])*(1-g.ribbon_flatten_pct/100),scale=target/rho;
            radius*=scale;tangent*=scale;
          }
          const k=iz*(nu+1)+iu;
          mid[k*3]=radius*cc-tangent*ss;mid[k*3+1]=radius*ss+tangent*cc;mid[k*3+2]=t*p.height_mm;
          let edge=Math.max(0,Math.min(1,Math.min(q,1-q)/0.12));edge=edge*edge*(3-2*edge);
          thickness[k]=g.ribbon_thickness_mm/(1+g.ribbon_stretch_pct/100*blend)*(0.35+0.65*edge);
        }
      }
      const offset=strip*perStrip;
      for(let iz=0;iz<=nz;iz++) for(let iu=0;iu<=nu;iu++) {
        const k=iz*(nu+1)+iu,ua=(iz*(nu+1)+Math.max(0,iu-1))*3,ub=(iz*(nu+1)+Math.min(nu,iu+1))*3;
        const za=(Math.max(0,iz-1)*(nu+1)+iu)*3,zb=(Math.min(nz,iz+1)*(nu+1)+iu)*3;
        const ux=mid[ub]-mid[ua],uy=mid[ub+1]-mid[ua+1],uz=mid[ub+2]-mid[ua+2];
        const zx=mid[zb]-mid[za],zy=mid[zb+1]-mid[za+1],zz=mid[zb+2]-mid[za+2];
        const nx=uy*zz-uz*zy,ny=uz*zx-ux*zz,nzv=ux*zy-uy*zx;
        const length=Math.hypot(nx,ny,nzv);
        if(length<1e-10) throw Error('Ribbon surface has a collapsed tangent; adjust width, curl or overlap');
        const h=thickness[k]*0.5/length;
        for(let side=0;side<2;side++) {
          const sign=side===0?1:-1,out=(offset+side*perSide+k)*3;
          positions[out]=mid[k*3]+sign*nx*h;positions[out+1]=mid[k*3+1]+sign*ny*h;
          positions[out+2]=iz===0?0:(iz===nz?p.height_mm:Math.max(0,Math.min(p.height_mm,mid[k*3+2]+sign*nzv*h)));
        }
      }
      if((g.ribbon_flatten_pct||0)>0) {
        for(let iz=0;iz<=nz;iz++) for(let iu=0;iu<nu;iu++) {
          const a=(iz*(nu+1)+iu)*3,b=a+3;
          for(let side=0;side<2;side++) {
            const out=(offset+side*perSide)*3;
            const dot=(positions[out+b]-positions[out+a])*(mid[b]-mid[a])+(positions[out+b+1]-positions[out+a+1])*(mid[b+1]-mid[a+1])+(positions[out+b+2]-positions[out+a+2])*(mid[b+2]-mid[a+2]);
            if(dot < -1e-10) throw Error('Flattening pinches a ribbon fold. Reduce flattening or thickness, or increase ribbon width.');
          }
        }
      }
      const at=(iz,iu)=>offset+iz*(nu+1)+iu;
      for(let iz=0;iz<nz;iz++) for(let iu=0;iu<nu;iu++) {
        const a=at(iz,iu),b=at(iz,iu+1),c=at(iz+1,iu+1),d=at(iz+1,iu);
        tri(a,b,c);tri(a,c,d);tri(a+perSide,d+perSide,c+perSide);tri(a+perSide,c+perSide,b+perSide);
      }
      const loop=[];
      for(let iu=0;iu<=nu;iu++) loop.push(at(0,iu));
      for(let iz=1;iz<=nz;iz++) loop.push(at(iz,nu));
      for(let iu=nu-1;iu>=0;iu--) loop.push(at(nz,iu));
      for(let iz=nz-1;iz>0;iz--) loop.push(at(iz,0));
      for(let k=0;k<loop.length;k++) {const a=loop[k],b=loop[(k+1)%loop.length];tri(a,a+perSide,b+perSide);tri(a,b+perSide,b);}
    }
    // Area-weighted normals from the exported indexed boundary, including caps.
    let signedVolume=0;
    for(let i=0;i<indices.length;i+=3) {
      const a=indices[i]*3,b=indices[i+1]*3,c=indices[i+2]*3;
      const ux=positions[b]-positions[a],uy=positions[b+1]-positions[a+1],uz=positions[b+2]-positions[a+2];
      const vx=positions[c]-positions[a],vy=positions[c+1]-positions[a+1],vz=positions[c+2]-positions[a+2];
      const nx=uy*vz-uz*vy,ny=uz*vx-ux*vz,nzv=ux*vy-uy*vx;
      signedVolume+=positions[a]*nx+positions[a+1]*ny+positions[a+2]*nzv;
      for(const k of [a,b,c]) {normals[k]+=nx;normals[k+1]+=ny;normals[k+2]+=nzv;}
    }
    for(let i=0;i<normals.length;i+=3) {
      const l=Math.hypot(normals[i],normals[i+1],normals[i+2])||1;
      normals[i]/=l;normals[i+1]/=l;normals[i+2]/=l;
      overhangs[i/3]=Math.asin(Math.max(0,-normals[i+2]))*180/Math.PI;
    }
    return {positions,indices,normals,overhangs,parts,roles,volumeCm3:signedVolume/6000};
  }
"""

# ===========================================================================
# MODULE: vase_studio.mesh_generator
# ===========================================================================

"""Parametric 3D vase and saucer manifold mesh generator for Orca Vase Studio."""

pass  # [bundled] hoisted __future__ import

from dataclasses import dataclass
import math
from typing import Any

try:
    import numpy as np
except ModuleNotFoundError:
    import os as _os
    from pathlib import Path as _Path
    import sys as _sys

    if _sys.platform == "win32":
        _appdata = _os.environ.get("APPDATA", "").strip()
        _orca_base = _Path(_appdata) / "OrcaSlicer" if _appdata else _Path.home() / "AppData" / "Roaming" / "OrcaSlicer"
    elif _sys.platform == "darwin":
        _orca_base = _Path.home() / "Library" / "Application Support" / "OrcaSlicer"
    else:
        _xdg = _os.environ.get("XDG_CONFIG_HOME", "").strip()
        _orca_base = (_Path(_xdg) if _xdg else (_Path.home() / ".config")) / "OrcaSlicer"

    _orca_pkg_dir = str(_orca_base / "python" / "packages" / f"cp{_sys.version_info.major}{_sys.version_info.minor}")
    if _orca_pkg_dir not in _sys.path:
        _sys.path.insert(0, _orca_pkg_dir)
    import numpy as np

pass  # [bundled] resolved intra-package import
pass  # [bundled] resolved intra-package import
pass  # [bundled] resolved intra-package import


@dataclass
class MeshData:
    vertices: np.ndarray      # float32, shape (V, 3), min Z == 0.0, centered at X=0, Y=0
    triangles: np.ndarray     # int32, shape (F, 3), outward CCW winding (right-hand rule)
    face_normals: np.ndarray  # float32, shape (F, 3), unit normals
    bounds_mm: dict[str, list[float]]  # {"min": [x,y,z], "max": [x,y,z], "size": [dx,dy,dz]}
    volume_cm3: float


# ---------------------------------------------------------------------------
# Section 2: Shared Mathematical Surface Evaluation (Python <-> WebGL2 Parity)
# ---------------------------------------------------------------------------

def _smoothstep(edge0: float, edge1: float, x: np.ndarray) -> np.ndarray:
    span = edge1 - edge0
    if span <= 1e-9:
        return np.where(x > edge0, 1.0, 0.0)
    u = np.clip((x - edge0) / span, 0.0, 1.0)
    return u * u * (3.0 - 2.0 * u)


def _prepare_knots(params: dict[str, Any]) -> tuple[np.ndarray, np.ndarray]:
    if params["use_custom_profile"]:
        raw = [[float(p[0]), float(p[1])] for p in params["profile_points"]]
    else:
        r_base = 0.5 * float(params["base_diameter_mm"])
        r_belly = 0.5 * float(params["belly_diameter_mm"])
        r_waist = 0.5 * float(params["waist_diameter_mm"])
        r_neck = 0.5 * float(params["neck_diameter_mm"])
        r_lip = max(4.0, r_neck + float(params["lip_flare_mm"]))
        raw = [
            [0.0, r_base],
            [float(params["belly_height_ratio"]), r_belly],
            [float(params["waist_height_ratio"]), r_waist],
            [0.92, r_neck],
            [1.0, r_lip],
        ]

    raw.sort(key=lambda pair: pair[0])
    raw[0][0] = 0.0
    raw[-1][0] = 1.0

    # Ensure strictly increasing z_norm knots so PCHIP never divides by zero
    dedup: list[list[float]] = [raw[0]]
    for z_k, r_k in raw[1:]:
        if z_k - dedup[-1][0] < 1e-4:
            if z_k >= 1.0:
                dedup[-1] = [1.0, r_k]
            else:
                dedup[-1][1] = 0.5 * (dedup[-1][1] + r_k)
        else:
            dedup.append([z_k, r_k])

    if len(dedup) < 2:
        dedup = [[0.0, raw[0][1]], [1.0, raw[-1][1]]]

    xs = np.array([p[0] for p in dedup], dtype=np.float64)
    ys = np.array([p[1] for p in dedup], dtype=np.float64)
    return xs, ys


def _pchip_interpolate(xs: np.ndarray, ys: np.ndarray, x_eval: np.ndarray) -> np.ndarray:
    """Monotone Piecewise Cubic Hermite Interpolating Polynomial (Fritsch-Carlson / PCHIP)."""
    m = len(xs)
    if m == 2:
        t = np.clip((x_eval - xs[0]) / max(xs[1] - xs[0], 1e-9), 0.0, 1.0)
        return ys[0] + t * (ys[1] - ys[0])

    h = np.diff(xs)
    delta = np.diff(ys) / h
    d = np.zeros(m, dtype=np.float64)

    # Interior slopes: weighted harmonic mean when adjacent secants share sign
    for k in range(1, m - 1):
        if delta[k - 1] * delta[k] > 0.0:
            w1 = 2.0 * h[k] + h[k - 1]
            w2 = h[k] + 2.0 * h[k - 1]
            d[k] = (w1 + w2) / (w1 / delta[k - 1] + w2 / delta[k])
        else:
            d[k] = 0.0

    # Shape-preserving endpoint slopes
    d0 = ((2.0 * h[0] + h[1]) * delta[0] - h[0] * delta[1]) / (h[0] + h[1])
    if d0 * delta[0] <= 0.0:
        d0 = 0.0
    elif (delta[0] * delta[1] <= 0.0) and (abs(d0) > abs(3.0 * delta[0])):
        d0 = 3.0 * delta[0]
    d[0] = d0

    dn = ((2.0 * h[-1] + h[-2]) * delta[-1] - h[-1] * delta[-2]) / (h[-1] + h[-2])
    if dn * delta[-1] <= 0.0:
        dn = 0.0
    elif (delta[-1] * delta[-2] <= 0.0) and (abs(dn) > abs(3.0 * delta[-1])):
        dn = 3.0 * delta[-1]
    d[-1] = dn

    x_clamped = np.clip(x_eval, xs[0], xs[-1])
    idx = np.searchsorted(xs, x_clamped, side="right") - 1
    idx = np.clip(idx, 0, m - 2)

    hk = h[idx]
    t = (x_clamped - xs[idx]) / hk
    t2 = t * t
    t3 = t2 * t

    h00 = 2.0 * t3 - 3.0 * t2 + 1.0
    h10 = t3 - 2.0 * t2 + t
    h01 = -2.0 * t3 + 3.0 * t2
    h11 = t3 - t2

    return h00 * ys[idx] + h10 * hk * d[idx] + h01 * ys[idx + 1] + h11 * hk * d[idx + 1]


def _hash3_u32(ix: np.ndarray, iy: np.ndarray, iz: np.ndarray, seed: int) -> np.ndarray:
    """Deterministic 32-bit integer hash matching JS Math.imul bit-for-bit."""
    ux = ix.astype(np.int64).astype(np.uint32)
    uy = iy.astype(np.int64).astype(np.uint32)
    uz = iz.astype(np.int64).astype(np.uint32)
    us = np.uint32(int(seed) & 0xFFFFFFFF)

    with np.errstate(over="ignore"):
        h = (
            ux * np.uint32(374761393)
            + uy * np.uint32(668265263)
            + uz * np.uint32(1274126177)
            + us * np.uint32(1597334677)
        )
        h = h ^ (h >> np.uint32(13))
        h = h * np.uint32(1274126177)
        h = h ^ (h >> np.uint32(16))

    return h.astype(np.float64) / 4294967295.0


def _value_noise_3d(cx: np.ndarray, cy: np.ndarray, cz: np.ndarray, octaves: int, seed: int) -> np.ndarray:
    total = np.zeros_like(cx, dtype=np.float64)
    amp_sum = 0.0
    freq = 1.0
    amp = 1.0

    for oct_idx in range(max(1, int(octaves))):
        x = cx * freq
        y = cy * freq
        z = cz * freq

        ix0 = np.floor(x).astype(np.int64)
        iy0 = np.floor(y).astype(np.int64)
        iz0 = np.floor(z).astype(np.int64)

        fx = x - ix0
        fy = y - iy0
        fz = z - iz0

        ux = fx * fx * (3.0 - 2.0 * fx)
        uy = fy * fy * (3.0 - 2.0 * fy)
        uz = fz * fz * (3.0 - 2.0 * fz)

        s_oct = int(seed)
        c000 = _hash3_u32(ix0, iy0, iz0, s_oct)
        c100 = _hash3_u32(ix0 + 1, iy0, iz0, s_oct)
        c010 = _hash3_u32(ix0, iy0 + 1, iz0, s_oct)
        c110 = _hash3_u32(ix0 + 1, iy0 + 1, iz0, s_oct)
        c001 = _hash3_u32(ix0, iy0, iz0 + 1, s_oct)
        c101 = _hash3_u32(ix0 + 1, iy0, iz0 + 1, s_oct)
        c011 = _hash3_u32(ix0, iy0 + 1, iz0 + 1, s_oct)
        c111 = _hash3_u32(ix0 + 1, iy0 + 1, iz0 + 1, s_oct)

        nx00 = c000 + ux * (c100 - c000)
        nx10 = c010 + ux * (c110 - c010)
        nx01 = c001 + ux * (c101 - c001)
        nx11 = c011 + ux * (c111 - c011)

        nxy0 = nx00 + uy * (nx10 - nx00)
        nxy1 = nx01 + uy * (nx11 - nx01)

        n_val = nxy0 + uz * (nxy1 - nxy0)
        total += amp * n_val
        amp_sum += amp
        freq *= 2.0
        amp *= 0.5

    return total / max(amp_sum, 1e-9)


def _compute_texture_displacement(
    z_grid: np.ndarray,
    z_norm_grid: np.ndarray,
    theta_grid: np.ndarray,
    theta_g: np.ndarray,
    textures: dict[str, Any],
    global_twist_rad: float,
) -> np.ndarray:
    dr = np.zeros_like(theta_g, dtype=np.float64)

    rib = textures["ribbed"]
    if rib["enabled"] and abs(rib["depth_mm"]) > 1e-9:
        count = float(rib["count"])
        duty = float(rib["duty_cycle"])
        sharp = float(rib["sharpness"])
        twist_rad = math.radians(float(rib["twist_deg"]))
        phase_rad = math.radians(float(rib["phase_deg"]))

        phi = np.mod((theta_grid + twist_rad * z_norm_grid + phase_rad) * count / (2.0 * math.pi), 1.0)
        u = np.abs(phi - 0.5) * 2.0
        t = np.clip(u / max(duty, 1e-6), 0.0, 1.0)
        w_smooth = 0.5 * (1.0 + np.cos(math.pi * t))
        w_sharp = 1.0 - t
        shape = (1.0 - sharp) * w_smooth + sharp * w_sharp
        dr += float(rib["depth_mm"]) * shape

    wav = textures["waves"]
    if wav["enabled"] and abs(wav["depth_mm"]) > 1e-9:
        wl = max(float(wav["vertical_wavelength_mm"]), 1.0)
        lobes = float(wav["angular_lobes"])
        mix = float(wav["interference_mix"])
        skew = float(wav["wave_skew"])
        phase_rad = math.radians(float(wav["phase_deg"]))

        kz = (2.0 * math.pi * z_grid / wl) + phase_rad
        ka = lobes * theta_grid + global_twist_rad * z_norm_grid
        w1 = np.sin(kz + ka + skew * np.sin(kz))
        w2 = np.sin(kz - ka)
        dr += float(wav["depth_mm"]) * ((1.0 - 0.5 * mix) * w1 + 0.5 * mix * w2)

    ori = textures["origami"]
    if ori["enabled"] and abs(ori["depth_mm"]) > 1e-9:
        c_around = float(ori["cells_around"])
        c_vert = float(ori["cells_vertical"])
        crease = float(ori["crease_sharpness"])
        stagger = float(ori["stagger"])

        v = z_norm_grid * c_vert
        tier = np.floor(v)
        fv = v - tier
        u = (theta_grid / (2.0 * math.pi)) * c_around + tier * stagger
        fu = u - np.floor(u)

        diamond = 1.0 - (np.abs(2.0 * fu - 1.0) + np.abs(2.0 * fv - 1.0))
        soft = np.sin(math.pi * (fu - 0.5)) * np.sin(math.pi * (fv - 0.5))
        val = crease * diamond + (1.0 - crease) * soft
        dr += float(ori["depth_mm"]) * val

    cel = textures["cellular"]
    if cel["enabled"] and abs(cel["depth_mm"]) > 1e-9:
        s_ang = float(cel["scale_angular"])
        s_vert = max(float(cel["scale_vertical_mm"]), 1.0)
        octaves = int(cel["octaves"])
        seed = int(cel["seed"])
        ridge = bool(cel["ridge_mode"])

        cyl_scale = s_ang / (2.0 * math.pi) * 4.0
        cx = np.cos(theta_g) * cyl_scale
        cy = np.sin(theta_g) * cyl_scale
        cz = z_grid / s_vert

        n = _value_noise_3d(cx, cy, cz, octaves, seed)
        val = (1.0 - 2.0 * np.abs(n - 0.5)) if ridge else (2.0 * (n - 0.5))
        dr += float(cel["depth_mm"]) * val

    geo = textures.get("geometric")
    if geo and geo["enabled"] and abs(geo["depth_mm"]) > 1e-9:
        dr += geometric_displacement(z_norm_grid, theta_g, geo)

    return dr


def evaluate_radius_grid(
    params: dict[str, Any],
    n_z: int | None = None,
    n_theta: int | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Evaluate outer vase surface radius grid (z_vals, theta_vals, radii_grid)."""
    p = normalize_params(params)
    nz = max(2, int(n_z)) if n_z is not None else int(p["resolution_vertical"])
    nt = max(3, int(n_theta)) if n_theta is not None else int(p["resolution_angular"])

    height_mm = float(p["height_mm"])
    z_vals = np.linspace(0.0, height_mm, nz, dtype=np.float64)
    z_norm = z_vals / height_mm
    theta_vals = np.linspace(0.0, 2.0 * math.pi, nt, endpoint=False, dtype=np.float64)

    # 1. Base silhouette R_base(z_norm) via monotone PCHIP
    knot_x, knot_r = _prepare_knots(p)
    r_base_1d = _pchip_interpolate(knot_x, knot_r, z_norm)

    z_grid = z_vals[:, None]
    z_norm_grid = z_norm[:, None]
    theta_grid = theta_vals[None, :]

    global_twist_rad = math.radians(float(p["global_twist_deg"]))
    theta_g = theta_grid + global_twist_rad * z_norm_grid

    # 2. Polygonal cross-section factor
    n_sides = int(p["polygon_sides"])
    if n_sides >= 3:
        alpha = math.pi / float(n_sides)
        two_alpha = 2.0 * alpha
        sector = np.mod(np.mod(theta_g, two_alpha) + two_alpha, two_alpha) - alpha
        poly_scale = math.cos(alpha) / np.cos(sector)
        roundness = float(p["polygon_roundness"])
        r_prof = r_base_1d[:, None] * ((1.0 - roundness) * poly_scale + roundness * 1.0)
    else:
        r_prof = np.broadcast_to(r_base_1d[:, None], (nz, nt)).copy()

    # 3. Vertical texture fade envelope E(z) (forced 0.0 at z == 0 for flat bed contact)
    bfade = float(p["bottom_fade_mm"])
    tfade = float(p["top_fade_mm"])
    if bfade <= 0.01:
        e_bot = np.where(z_vals > 1e-9, 1.0, 0.0)
    else:
        e_bot = _smoothstep(0.0, bfade, z_vals)
        e_bot[0] = 0.0

    if tfade <= 0.01:
        e_top = np.ones_like(z_vals)
    else:
        e_top = _smoothstep(0.0, tfade, height_mm - z_vals)

    env = (e_bot * e_top)[:, None]

    # 4. Combinable surface textures
    dr = _compute_texture_displacement(
        z_grid=z_grid,
        z_norm_grid=z_norm_grid,
        theta_grid=theta_grid,
        theta_g=theta_g,
        textures=p["textures"],
        global_twist_rad=global_twist_rad,
    )

    radii = np.maximum(6.0, r_prof + env * dr)

    # 5. Optional overhang slope clamping (2-pass 1D Lipschitz projection)
    if p["auto_clamp_overhang"] and nz >= 2:
        dz = height_mm / float(nz - 1)
        max_dr = dz * math.tan(math.radians(float(p["max_safe_overhang_deg"])))
        for i in range(nz - 1):
            radii[i + 1] = np.clip(radii[i + 1], radii[i] - max_dr, radii[i] + max_dr)
        for i in range(nz - 2, -1, -1):
            radii[i] = np.clip(radii[i], radii[i + 1] - max_dr, radii[i + 1] + max_dr)
        radii = np.maximum(6.0, radii)

    return z_vals, theta_vals, radii


# ---------------------------------------------------------------------------
# Watertight 2-Manifold Mesh Construction Primitives
# ---------------------------------------------------------------------------

class _MeshBuilder:
    """Collects indexed vertices and CCW outward-facing triangles."""

    def __init__(self) -> None:
        self._verts_chunks: list[np.ndarray] = []
        self._tris_chunks: list[np.ndarray] = []
        self._v_count: int = 0

    @property
    def vertex_count(self) -> int:
        return self._v_count

    def add_vertices(self, pts: np.ndarray) -> np.ndarray:
        arr = np.asarray(pts, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr[None, :]
        n = arr.shape[0]
        start = self._v_count
        self._verts_chunks.append(arr)
        self._v_count += n
        return np.arange(start, start + n, dtype=np.int32)

    def add_vertex(self, x: float, y: float, z: float) -> int:
        idx = self._v_count
        self._verts_chunks.append(np.array([[x, y, z]], dtype=np.float64))
        self._v_count += 1
        return idx

    def add_polar_ring(self, radii: np.ndarray | float, thetas: np.ndarray, z: float | np.ndarray) -> np.ndarray:
        r_arr = np.broadcast_to(np.asarray(radii, dtype=np.float64), thetas.shape)
        z_arr = np.broadcast_to(np.asarray(z, dtype=np.float64), thetas.shape)
        pts = np.column_stack((r_arr * np.cos(thetas), r_arr * np.sin(thetas), z_arr))
        return self.add_vertices(pts)

    def add_circle_ring(self, cx: float, cy: float, radius: float, z: float, count: int) -> np.ndarray:
        phis = np.linspace(0.0, 2.0 * math.pi, count, endpoint=False, dtype=np.float64)
        pts = np.column_stack((cx + radius * np.cos(phis), cy + radius * np.sin(phis), np.full(count, z, dtype=np.float64)))
        return self.add_vertices(pts)

    def add_triangles(self, tris: np.ndarray) -> None:
        arr = np.asarray(tris, dtype=np.int32)
        if arr.size > 0:
            self._tris_chunks.append(arr.reshape(-1, 3))

    def add_quad_strip(self, ring_a: np.ndarray, ring_b: np.ndarray, reverse: bool = False) -> None:
        """Connect two equal-length closed CCW rings.

        With reverse=False, normal is (+dz * r_hat - dr * z_hat):
        - upward outer wall (dz > 0) -> outward (+r_hat)
        - inward top rim (dr < 0) -> upward (+z_hat)
        - downward inner cavity wall (dz < 0) -> inward (-r_hat)
        """
        a0 = ring_a
        a1 = np.roll(ring_a, -1)
        b0 = ring_b
        b1 = np.roll(ring_b, -1)
        if not reverse:
            t1 = np.column_stack((a0, a1, b1))
            t2 = np.column_stack((a0, b1, b0))
        else:
            t1 = np.column_stack((a0, b1, a1))
            t2 = np.column_stack((a0, b0, b1))
        self.add_triangles(np.vstack((t1, t2)))

    def add_tube_grid(self, rings: list[np.ndarray], reverse: bool = False) -> None:
        """Vectorized quad-strip across an ordered sequence of equal-length rings."""
        arr = np.asarray(rings, dtype=np.int32)  # (S, M)
        a0 = arr[:-1, :]
        a1 = np.roll(a0, -1, axis=1)
        b0 = arr[1:, :]
        b1 = np.roll(b0, -1, axis=1)
        if not reverse:
            t1 = np.stack((a0, a1, b1), axis=-1).reshape(-1, 3)
            t2 = np.stack((a0, b1, b0), axis=-1).reshape(-1, 3)
        else:
            t1 = np.stack((a0, b1, a1), axis=-1).reshape(-1, 3)
            t2 = np.stack((a0, b0, b1), axis=-1).reshape(-1, 3)
        self.add_triangles(np.vstack((t1, t2)))

    def add_disk_fan(self, center_idx: int, ring: np.ndarray, normal_up: bool = True) -> None:
        m = len(ring)
        c = np.full(m, center_idx, dtype=np.int32)
        r0 = ring
        r1 = np.roll(ring, -1)
        if normal_up:
            tris = np.column_stack((c, r0, r1))
        else:
            tris = np.column_stack((c, r1, r0))
        self.add_triangles(tris)

    def get_vertices_array(self) -> np.ndarray:
        if not self._verts_chunks:
            return np.zeros((0, 3), dtype=np.float64)
        return np.vstack(self._verts_chunks)

    def build(self) -> MeshData:
        verts64 = self.get_vertices_array()
        tris = np.vstack(self._tris_chunks).astype(np.int32) if self._tris_chunks else np.zeros((0, 3), dtype=np.int32)

        # Anchor min Z cleanly at exact 0.0 in float32
        z_min = float(verts64[:, 2].min()) if len(verts64) else 0.0
        verts64[:, 2] -= z_min
        verts64[np.abs(verts64[:, 2]) < 1e-7, 2] = 0.0

        verts32 = verts64.astype(np.float32)
        if len(verts32):
            z_min32 = float(verts32[:, 2].min())
            if z_min32 != 0.0:
                verts32[:, 2] -= np.float32(z_min32)
            verts32[np.abs(verts32[:, 2]) < 1e-7, 2] = np.float32(0.0)

        # Compute exact face normals & signed volume from float32 vertex positions
        v0 = verts32[tris[:, 0]].astype(np.float64)
        v1 = verts32[tris[:, 1]].astype(np.float64)
        v2 = verts32[tris[:, 2]].astype(np.float64)

        cross = np.cross(v1 - v0, v2 - v0)
        norms = np.linalg.norm(cross, axis=1, keepdims=True)
        face_normals = (cross / np.maximum(norms, 1e-30)).astype(np.float32)

        signed_vol_mm3 = float(np.sum(np.einsum("ij,ij->i", v0, cross)) / 6.0)
        volume_cm3 = signed_vol_mm3 / 1000.0

        vmin = verts32.min(axis=0)
        vmax = verts32.max(axis=0)
        vsize = vmax - vmin
        bounds_mm = {
            "min": [float(vmin[0]), float(vmin[1]), float(vmin[2])],
            "max": [float(vmax[0]), float(vmax[1]), float(vmax[2])],
            "size": [float(vsize[0]), float(vsize[1]), float(vsize[2])],
        }

        return MeshData(
            vertices=verts32,
            triangles=tris,
            face_normals=face_normals,
            bounds_mm=bounds_mm,
            volume_cm3=float(volume_cm3),
        )


def _bridge_closed_loops_up(
    verts_xy: np.ndarray,
    loop_in: list[int] | np.ndarray,
    loop_out: list[int] | np.ndarray,
    center_xy: tuple[float, float],
) -> np.ndarray:
    """Triangulate the annular region between two star-shaped closed CCW loops (normal +Z).

    Guarantees:
    - Outer loop edges emitted once as (O_q, O_{q+1})
    - Inner loop edges emitted once as (I_{p+1}, I_p)
    - Every internal spoke emitted once forward and once backward (strict 2-manifold)
    """
    lin = [int(i) for i in loop_in]
    lout = [int(i) for i in loop_out]
    m1 = len(lin)
    m2 = len(lout)
    cx, cy = center_xy

    ang_in: list[float] = []
    for p, idx in enumerate(lin):
        a = math.atan2(float(verts_xy[idx, 1]) - cy, float(verts_xy[idx, 0]) - cx)
        if p > 0:
            while a <= ang_in[-1]:
                a += 2.0 * math.pi
        ang_in.append(a)
    ang_in.append(ang_in[0] + 2.0 * math.pi)

    raw_out = [
        math.atan2(float(verts_xy[idx, 1]) - cy, float(verts_xy[idx, 0]) - cx)
        for idx in lout
    ]
    best_s = min(
        range(m2),
        key=lambda s: abs(((raw_out[s] - ang_in[0] + math.pi) % (2.0 * math.pi)) - math.pi),
    )
    lout = lout[best_s:] + lout[:best_s]

    a0 = math.atan2(float(verts_xy[lout[0], 1]) - cy, float(verts_xy[lout[0], 0]) - cx)
    while a0 - ang_in[0] > math.pi:
        a0 -= 2.0 * math.pi
    while ang_in[0] - a0 > math.pi:
        a0 += 2.0 * math.pi

    ang_out: list[float] = [a0]
    for q in range(1, m2):
        idx = lout[q]
        a = math.atan2(float(verts_xy[idx, 1]) - cy, float(verts_xy[idx, 0]) - cx)
        while a <= ang_out[-1]:
            a += 2.0 * math.pi
        ang_out.append(a)
    ang_out.append(ang_out[0] + 2.0 * math.pi)

    tris: list[tuple[int, int, int]] = []
    p = 0
    q = 0

    while p < m1 or q < m2:
        if p == m1:
            advance_out = True
        elif q == m2:
            advance_out = False
        else:
            skew_if_in = abs(ang_in[p + 1] - ang_out[q])
            skew_if_out = abs(ang_out[q + 1] - ang_in[p])
            advance_out = skew_if_out < skew_if_in

        if advance_out:
            tris.append((lin[p % m1], lout[q % m2], lout[(q + 1) % m2]))
            q += 1
        else:
            tris.append((lin[p % m1], lout[q % m2], lin[(p + 1) % m1]))
            p += 1

    return np.array(tris, dtype=np.int32)


def _drainage_zone_radii(r_avail: float) -> tuple[float, float]:
    """Return (r_collar, r_guard) strictly inside r_avail with guaranteed manifold margins."""
    r_av = max(2.2, float(r_avail))
    safe_margin = max(0.35, 0.10 * r_av)
    r_usable = max(1.2, r_av - safe_margin)
    r_guard = min(r_av - 0.15, max(r_usable + 0.10, r_av - 0.50 * safe_margin))
    r_collar = 0.92 * r_usable
    return r_collar, r_guard


def _compute_drainage_layout(
    drainage_cfg: dict[str, Any],
    r_avail: float,
) -> list[tuple[float, float, float]]:
    """Compute safe non-overlapping (cx, cy, r_hole) list for 1..9 holes inside r_avail."""
    k = int(drainage_cfg["hole_count"])
    req_r = 0.5 * float(drainage_cfg["hole_diameter_mm"])
    req_ratio = float(drainage_cfg["ring_radius_ratio"])
    r_collar, _ = _drainage_zone_radii(r_avail)

    if k <= 1:
        max_safe_r = 0.68 * r_collar
        r_h = max(0.20, min(req_r, max_safe_r))
        return [(0.0, 0.0, min(r_h, max_safe_r))]

    if k == 2:
        eff_ratio = req_ratio if req_ratio >= 0.15 else 0.45
        r_ring = min(max(0.36 * r_collar, eff_ratio * r_avail), 0.68 * r_collar)
        max_safe_r = 0.60 * min(r_ring, r_collar - r_ring)
        r_h = max(0.18, min(req_r, max_safe_r))
        r_h = min(r_h, max_safe_r)
        return [(r_ring, 0.0, r_h), (-r_ring, 0.0, r_h)]

    eff_ratio = req_ratio if req_ratio >= 0.15 else 0.48
    r_ring = min(max(0.42 * r_collar, eff_ratio * r_avail), 0.72 * r_collar)
    dpsi = math.pi / float(k)
    r_hub = 0.32 * r_ring
    max_safe_r = 0.60 * min(r_ring * math.sin(dpsi), r_ring - r_hub, r_collar - r_ring)
    r_h = max(0.18, min(req_r, max_safe_r))
    r_h = min(r_h, max_safe_r)

    holes: list[tuple[float, float, float]] = []
    for c in range(k):
        psi = 2.0 * math.pi * float(c) / float(k)
        holes.append((r_ring * math.cos(psi), r_ring * math.sin(psi), r_h))
    return holes


def _add_planar_disk_with_holes(
    mb: _MeshBuilder,
    outer_ring: np.ndarray,
    z_plane: float,
    holes: list[tuple[float, float, float]],
    r_avail: float,
    normal_up: bool,
    m_hole: int = 32,
) -> list[np.ndarray]:
    """Triangulate a planar disk bounded by outer_ring with 0..9 circular holes.

    Uses a radial polar guard ring + strictly convex sector decomposition + loop bridging
    so zero triangles can flip or degenerate even on sharp polygonal/textured profiles
    or 25 mm walls with 9 holes, and every shared edge is traversed once in each direction.
    """
    k = len(holes)
    if k == 0:
        c_idx = mb.add_vertex(0.0, 0.0, z_plane)
        mb.add_disk_fan(c_idx, outer_ring, normal_up=normal_up)
        return []

    r_collar, r_guard = _drainage_zone_radii(r_avail)

    # Project outer_ring radially onto a pure circular guard_ring at r_guard < r_avail
    verts_init = mb.get_vertices_array()
    outer_xy = verts_init[outer_ring, :2]
    outer_norms = np.maximum(np.hypot(outer_xy[:, 0], outer_xy[:, 1]), 1e-9)
    guard_pts = np.column_stack((
        (r_guard / outer_norms) * outer_xy[:, 0],
        (r_guard / outer_norms) * outer_xy[:, 1],
        np.full(len(outer_ring), z_plane, dtype=np.float64),
    ))
    guard_ring = mb.add_vertices(guard_pts)

    o0 = np.asarray(outer_ring, dtype=np.int32)
    o1 = np.roll(o0, -1)
    g0 = guard_ring
    g1 = np.roll(g0, -1)

    hole_rings: list[np.ndarray] = [
        mb.add_circle_ring(cx, cy, rh, z_plane, m_hole)
        for (cx, cy, rh) in holes
    ]

    tris_list: list[np.ndarray] = [
        np.vstack((
            np.column_stack((o0, o1, g1)),
            np.column_stack((o0, g1, g0)),
        ))
    ]

    if k == 1:
        verts_xy = mb.get_vertices_array()[:, :2]
        cx, cy, _ = holes[0]
        tris_list.append(_bridge_closed_loops_up(verts_xy, hole_rings[0], guard_ring, (cx, cy)))

    elif k == 2:
        m_semi = 24
        n_diam = 16
        bot_pole = mb.add_vertex(0.0, -r_collar, z_plane)
        top_pole = mb.add_vertex(0.0, r_collar, z_plane)

        right_angs = np.linspace(-0.5 * math.pi, 0.5 * math.pi, m_semi + 1, dtype=np.float64)[1:-1]
        right_semi = mb.add_vertices(
            np.column_stack((r_collar * np.cos(right_angs), r_collar * np.sin(right_angs), np.full(len(right_angs), z_plane)))
        )

        left_angs = np.linspace(0.5 * math.pi, 1.5 * math.pi, m_semi + 1, dtype=np.float64)[1:-1]
        left_semi = mb.add_vertices(
            np.column_stack((r_collar * np.cos(left_angs), r_collar * np.sin(left_angs), np.full(len(left_angs), z_plane)))
        )

        diam_ys = np.linspace(-r_collar, r_collar, n_diam + 1, dtype=np.float64)[1:-1]
        diam_mid = mb.add_vertices(
            np.column_stack((np.zeros(len(diam_ys)), diam_ys, np.full(len(diam_ys), z_plane)))
        )

        # Right half-disk CCW around (+r_ring, 0)
        cell_0 = [bot_pole, *right_semi.tolist(), top_pole, *diam_mid[::-1].tolist()]
        # Left half-disk CCW around (-r_ring, 0)
        cell_1 = [top_pole, *left_semi.tolist(), bot_pole, *diam_mid.tolist()]
        # Full collar loop CCW around (0, 0)
        collar_ring = [bot_pole, *right_semi.tolist(), top_pole, *left_semi.tolist()]

        verts_xy = mb.get_vertices_array()[:, :2]
        tris_list.append(_bridge_closed_loops_up(verts_xy, hole_rings[0], cell_0, (holes[0][0], holes[0][1])))
        tris_list.append(_bridge_closed_loops_up(verts_xy, hole_rings[1], cell_1, (holes[1][0], holes[1][1])))
        tris_list.append(_bridge_closed_loops_up(verts_xy, collar_ring, guard_ring, (0.0, 0.0)))

    else:
        r_ring = math.hypot(holes[0][0], holes[0][1])
        dpsi = math.pi / float(k)
        r_hub = 0.32 * r_ring

        n_spoke = 14
        n_chord = 6
        m_arc = max(12, int(round(64.0 / float(k))))

        spoke_angs = [2.0 * math.pi * float(c) / float(k) - dpsi for c in range(k)]
        spoke_radii = np.linspace(r_hub, r_collar, n_spoke + 1, dtype=np.float64)

        spokes: list[np.ndarray] = []
        for ang in spoke_angs:
            pts = np.column_stack((
                spoke_radii * math.cos(ang),
                spoke_radii * math.sin(ang),
                np.full(len(spoke_radii), z_plane),
            ))
            spokes.append(mb.add_vertices(pts))

        verts_so_far = mb.get_vertices_array()
        chord_interiors: list[np.ndarray] = []
        arc_interiors: list[np.ndarray] = []
        t_chord = np.linspace(0.0, 1.0, n_chord + 1, dtype=np.float64)[1:-1][:, None]
        for c in range(k):
            c_next = (c + 1) % k
            u0 = verts_so_far[spokes[c][0]]
            u1 = verts_so_far[spokes[c_next][0]]
            c_pts = u0[None, :] + t_chord * (u1 - u0)[None, :]
            c_pts[:, 2] = z_plane
            chord_interiors.append(mb.add_vertices(c_pts))

            ang0 = spoke_angs[c]
            ang1 = ang0 + 2.0 * dpsi
            a_pts = np.linspace(ang0, ang1, m_arc + 1, dtype=np.float64)[1:-1]
            arc_interiors.append(
                mb.add_vertices(
                    np.column_stack((r_collar * np.cos(a_pts), r_collar * np.sin(a_pts), np.full(len(a_pts), z_plane)))
                )
            )

        # Center hub k-gon fan (+Z first; flipped at end if not normal_up)
        hub_center = mb.add_vertex(0.0, 0.0, z_plane)
        hub_loop: list[int] = []
        for c in range(k):
            hub_loop.append(int(spokes[c][0]))
            hub_loop.extend(chord_interiors[c].tolist())
        hc = np.full(len(hub_loop), hub_center, dtype=np.int32)
        hr0 = np.array(hub_loop, dtype=np.int32)
        hr1 = np.roll(hr0, -1)
        tris_list.append(np.column_stack((hc, hr0, hr1)))

        collar_ring = []
        for c in range(k):
            collar_ring.append(int(spokes[c][-1]))
            collar_ring.extend(arc_interiors[c].tolist())

        verts_xy = mb.get_vertices_array()[:, :2]
        for c in range(k):
            c_next = (c + 1) % k
            cell_loop: list[int] = [
                *spokes[c][:-1].tolist(),              # U_c .. before W_c (outward)
                int(spokes[c][-1]),                    # W_c
                *arc_interiors[c].tolist(),            # collar arc CCW
                *spokes[c_next][::-1][:-1].tolist(),   # W_{c+1} .. before U_{c+1} (inward)
                int(spokes[c_next][0]),                # U_{c+1}
                *chord_interiors[c][::-1].tolist(),    # inner chord back toward U_c
            ]
            tris_list.append(
                _bridge_closed_loops_up(verts_xy, hole_rings[c], cell_loop, (holes[c][0], holes[c][1]))
            )

        tris_list.append(_bridge_closed_loops_up(verts_xy, collar_ring, guard_ring, (0.0, 0.0)))

    all_tris = np.vstack(tris_list)
    if not normal_up:
        all_tris = all_tris[:, [0, 2, 1]]
    mb.add_triangles(all_tris)
    return hole_rings


# ---------------------------------------------------------------------------
# Public Mesh Generators (Section 3)
# ---------------------------------------------------------------------------

def _generate_vase_body_mesh(params: dict[str, Any], layer_height_mm: float = 0.2) -> MeshData:
    """Generate a 100% closed, watertight 2-manifold vase mesh for spiral_vase or shelled_hollow."""
    p = normalize_params(params)
    lh = max(0.05, min(1.0, float(layer_height_mm)))
    z_vals, theta_vals, radii_grid = evaluate_radius_grid(p)
    nz, _ = radii_grid.shape
    height_mm = float(p["height_mm"])

    mb = _MeshBuilder()
    drain_cfg = p["drainage"]
    drain_enabled = bool(drain_cfg["enabled"])

    if p["print_mode"] == "spiral_vase":
        # Outer wall rings from Z = 0 to Z = height_mm
        outer_rings: list[np.ndarray] = [
            mb.add_polar_ring(radii_grid[i], theta_vals, float(z_vals[i]))
            for i in range(nz)
        ]
        mb.add_tube_grid(outer_rings, reverse=False)

        # Top solid cap at Z = height_mm (+Z normal)
        top_center = mb.add_vertex(0.0, 0.0, height_mm)
        mb.add_disk_fan(top_center, outer_rings[-1], normal_up=True)

        # Bottom cap at Z = 0.0 (-Z normal), with optional blind drainage cavities
        if not drain_enabled:
            bot_center = mb.add_vertex(0.0, 0.0, 0.0)
            mb.add_disk_fan(bot_center, outer_rings[0], normal_up=False)
        else:
            z_cap = min(
                float(p["spiral_bottom_layers"]) * lh + 0.30,
                0.34 * height_mm,
            )
            z_cap = max(0.45, z_cap)
            sub_cap_mask = z_vals <= (z_cap + 1e-3)
            r_avail = float(radii_grid[sub_cap_mask].min()) if np.any(sub_cap_mask) else float(radii_grid[0].min())
            holes = _compute_drainage_layout(drain_cfg, r_avail)
            bot_hole_rings = _add_planar_disk_with_holes(
                mb=mb,
                outer_ring=outer_rings[0],
                z_plane=0.0,
                holes=holes,
                r_avail=r_avail,
                normal_up=False,
            )
            m_hole = len(bot_hole_rings[0])
            for idx_h, (cx, cy, rh) in enumerate(holes):
                top_hole_ring = mb.add_circle_ring(cx, cy, rh, z_cap, m_hole)
                # Tunnel wall facing inward into blind cavity (reverse=True)
                mb.add_quad_strip(bot_hole_rings[idx_h], top_hole_ring, reverse=True)
                # Blind cavity ceiling facing -Z into cavity
                roof_center = mb.add_vertex(cx, cy, z_cap)
                mb.add_disk_fan(roof_center, top_hole_ring, normal_up=False)

        return mb.build()

    # Mode 2: shelled_hollow (true thick-walled hollow shell with optional lip bevel & through-drainage)
    wall_t = float(p["wall_thickness_mm"])
    effective_bottom = min(float(p["bottom_thickness_mm"]), height_mm * 0.65)
    z_floor = max(1.0, effective_bottom)

    if nz >= 5:
        r_for_slope = (
            0.25 * np.vstack((radii_grid[0:1], radii_grid[:-1]))
            + 0.50 * radii_grid
            + 0.25 * np.vstack((radii_grid[1:], radii_grid[-1:]))
        )
    else:
        r_for_slope = radii_grid
    slope_z = np.gradient(r_for_slope, z_vals, axis=0)
    slope_z = np.clip(slope_z, -1.75, 1.75)
    extra_radial = np.minimum(wall_t * (np.sqrt(1.0 + slope_z * slope_z) - 1.0), 8.0)
    radial_wall = wall_t + extra_radial

    # Smooth C1 clamp above min_inner_r = 3.0 mm so narrow waists with 25 mm walls never invert or crease
    min_inner_r = 3.0
    min_wall_gap = min(0.65, 0.80 * wall_t)
    delta_in = (radii_grid - radial_wall) - min_inner_r
    inner_grid = min_inner_r + 0.5 * (delta_in + np.sqrt(delta_in * delta_in + 0.16))
    inner_grid = np.minimum(inner_grid, radii_grid - min_wall_gap)
    inner_grid = np.maximum(min_inner_r, inner_grid)

    if p["auto_clamp_overhang"] and nz >= 2:
        dz = height_mm / float(nz - 1)
        max_dr = dz * math.tan(math.radians(float(p["max_safe_overhang_deg"])))
        for i in range(nz - 1):
            inner_grid[i + 1] = np.clip(inner_grid[i + 1], inner_grid[i] - max_dr, inner_grid[i] + max_dr)
        for i in range(nz - 2, -1, -1):
            inner_grid[i] = np.clip(inner_grid[i], inner_grid[i + 1] - max_dr, inner_grid[i + 1] + max_dr)
        inner_grid = np.minimum(inner_grid, radii_grid - min_wall_gap)
        inner_grid = np.maximum(min_inner_r, inner_grid)

    # Determine safe lip bevel radius
    top_wall_span = float(np.min(radii_grid[-1] - inner_grid[-1]))
    bevel = min(
        float(p["lip_bevel_mm"]),
        0.42 * max(0.0, top_wall_span),
        0.15 * (height_mm - z_floor),
    )

    profile_rings: list[np.ndarray] = []

    if bevel > 0.08:
        z_lip_base = height_mm - bevel
        # Outer wall up to z_lip_base (keep >= 0.05 mm Z margin so adjacent rings never quantize-collapse)
        outer_mask = z_vals < (z_lip_base - 0.05)
        for i in np.nonzero(outer_mask)[0]:
            profile_rings.append(mb.add_polar_ring(radii_grid[i], theta_vals, float(z_vals[i])))

        # Interpolate outer & inner radii cleanly at z_lip_base
        r_out_lip = np.array([np.interp(z_lip_base, z_vals, radii_grid[:, j]) for j in range(len(theta_vals))])
        r_in_lip = np.array([np.interp(z_lip_base, z_vals, inner_grid[:, j]) for j in range(len(theta_vals))])
        r_in_lip = np.minimum(r_in_lip, r_out_lip - min_wall_gap)
        r_in_lip = np.maximum(min_inner_r, r_in_lip)

        r_mid = 0.5 * (r_out_lip + r_in_lip)
        half_w = 0.5 * (r_out_lip - r_in_lip)

        # Semicircular lip arch peaking at exact Z = height_mm (gamma = pi/2)
        for gamma in (0.0, 0.25 * math.pi, 0.5 * math.pi, 0.75 * math.pi, math.pi):
            z_a = height_mm if abs(gamma - 0.5 * math.pi) < 1e-9 else (z_lip_base + bevel * math.sin(gamma))
            r_a = r_mid + half_w * math.cos(gamma)
            profile_rings.append(mb.add_polar_ring(r_a, theta_vals, z_a))

        z_inner_top = z_lip_base
    else:
        for i in range(nz):
            profile_rings.append(mb.add_polar_ring(radii_grid[i], theta_vals, float(z_vals[i])))
        profile_rings.append(mb.add_polar_ring(inner_grid[-1], theta_vals, height_mm))
        z_inner_top = height_mm

    # Inner cavity wall descending from below z_inner_top down to z_floor
    inner_mask = (z_vals < z_inner_top - 0.05) & (z_vals > z_floor + 0.05)
    for i in np.nonzero(inner_mask)[0][::-1]:
        profile_rings.append(mb.add_polar_ring(inner_grid[i], theta_vals, float(z_vals[i])))

    r_in_floor = np.array([np.interp(z_floor, z_vals, inner_grid[:, j]) for j in range(len(theta_vals))])
    r_in_floor = np.maximum(min_inner_r, r_in_floor)
    profile_rings.append(mb.add_polar_ring(r_in_floor, theta_vals, z_floor))

    # Connect continuous meridian revolution (outer wall -> lip -> inner cavity wall)
    mb.add_tube_grid(profile_rings, reverse=False)

    outer_bot_ring = profile_rings[0]
    inner_floor_ring = profile_rings[-1]

    if not drain_enabled:
        bot_center = mb.add_vertex(0.0, 0.0, 0.0)
        mb.add_disk_fan(bot_center, outer_bot_ring, normal_up=False)

        floor_center = mb.add_vertex(0.0, 0.0, z_floor)
        mb.add_disk_fan(floor_center, inner_floor_ring, normal_up=True)
    else:
        sub_floor_mask = z_vals <= (z_floor + 1e-3)
        min_outer_below_floor = (
            float(radii_grid[sub_floor_mask].min())
            if np.any(sub_floor_mask)
            else float(radii_grid[0].min())
        )
        r_avail = max(min_inner_r, float(min(min_outer_below_floor - min_wall_gap, r_in_floor.min())))
        holes = _compute_drainage_layout(drain_cfg, r_avail)

        bot_hole_rings = _add_planar_disk_with_holes(
            mb=mb,
            outer_ring=outer_bot_ring,
            z_plane=0.0,
            holes=holes,
            r_avail=r_avail,
            normal_up=False,
        )
        top_hole_rings = _add_planar_disk_with_holes(
            mb=mb,
            outer_ring=inner_floor_ring,
            z_plane=z_floor,
            holes=holes,
            r_avail=r_avail,
            normal_up=True,
        )
        for idx_h in range(len(holes)):
            mb.add_quad_strip(bot_hole_rings[idx_h], top_hole_rings[idx_h], reverse=True)

    return mb.build()


def generate_vase_mesh(params: dict[str, Any], layer_height_mm: float = 0.2) -> MeshData:
    """Generate the vase, or the reference-style cup plus closed curled ribbons.

    Ribbons and cup deliberately retain separate indexed boundaries; overlaps
    are not reported as a Boolean union or unique material volume.
    """
    p = normalize_params(params)
    g = p["textures"]["geometric"]
    if not (g["enabled"] and g["pattern"] == "folded_petals"):
        return _generate_vase_body_mesh(p, layer_height_mm)
    plan = ribbon_plan(p)
    if plan["triangles"] > 3_000_000:
        raise ValueError("Ribbon mesh is too large. Reduce ribbon count or choose a lower ribbon quality.")
    _, _, radii = evaluate_radius_grid(p, n_z=plan["nz"] + 1, n_theta=3)
    if float(radii.min()) - p["wall_thickness_mm"] <= 2:
        raise ValueError("The cup is too narrow for its wall. Increase the profile diameter or reduce wall thickness.")
    cup = _generate_vase_body_mesh(p, layer_height_mm)
    verts, tris = build_ribbon_mesh(p, radii[:, 0])
    builder = _MeshBuilder()
    builder.add_vertices(cup.vertices)
    builder.add_triangles(cup.triangles)
    start = builder.vertex_count
    builder.add_vertices(verts)
    builder.add_triangles(tris + start)
    return builder.build()


def generate_saucer_mesh(params: dict[str, Any]) -> MeshData:
    """Generate a watertight 2-manifold matching plant saucer tray centered at (0, 0), min(Z) == 0.0."""
    p = normalize_params(params)
    sc = p["saucer"]

    nt = max(96, min(240, int(p["resolution_angular"])))
    theta_vals = np.linspace(0.0, 2.0 * math.pi, nt, endpoint=False, dtype=np.float64)

    # Account for custom profile or polygonal vase base radius so the vase always fits comfortably
    _, _, vase_base_radii = evaluate_radius_grid(p, n_z=12, n_theta=nt)
    vase_foot_radius = max(0.5 * float(p["base_diameter_mm"]), float(vase_base_radii[0].max()))

    r_saucer_inner = vase_foot_radius + float(sc["clearance_mm"])
    rim_h = float(sc["rim_height_mm"])
    wall_t = float(sc["wall_thickness_mm"])
    floor_t = min(float(sc["floor_thickness_mm"]), rim_h - 3.0)
    floor_t = max(1.2, floor_t)
    ribs_h = min(float(sc["inner_ribs_height_mm"]), 0.45 * (rim_h - floor_t))
    ribs_h = max(0.0, ribs_h)

    flare_tan = math.tan(math.radians(12.0))
    n_wall = 28
    z_out = np.linspace(0.0, rim_h, n_wall, dtype=np.float64)
    z_out_norm = z_out / max(rim_h, 1.0)

    r_out_base = (r_saucer_inner + wall_t) + z_out * flare_tan
    r_out_grid = np.broadcast_to(r_out_base[:, None], (n_wall, nt)).copy()

    # Optional matching outer vase texture with clean bed/rim fade
    if sc["match_vase_texture"]:
        e_bot = _smoothstep(0.0, min(3.5, 0.25 * rim_h), z_out)
        e_bot[0] = 0.0
        e_top = _smoothstep(0.0, min(3.0, 0.22 * rim_h), rim_h - z_out)
        env = (e_bot * e_top)[:, None]

        twist_rad = math.radians(float(p["global_twist_deg"])) * 0.25
        theta_g = theta_vals[None, :] + twist_rad * z_out_norm[:, None]
        dr_tex = _compute_texture_displacement(
            z_grid=z_out[:, None],
            z_norm_grid=z_out_norm[:, None],
            theta_grid=theta_vals[None, :],
            theta_g=theta_g,
            textures=p["textures"],
            global_twist_rad=twist_rad,
        )
        max_tex = 0.45 * wall_t
        r_out_grid += env * np.clip(0.40 * dr_tex, -max_tex, max_tex)

    mb = _MeshBuilder()
    rings: list[np.ndarray] = []

    # 1. Outer flared wall from Z = 0 up to Z = rim_h - bevel
    lip_r = 0.5 * wall_t
    z_arch_base = max(floor_t + 1.0, rim_h - lip_r)
    for i in range(n_wall):
        if z_out[i] < z_arch_base - 1e-4:
            rings.append(mb.add_polar_ring(r_out_grid[i], theta_vals, float(z_out[i])))

    # 2. Smooth rounded top rim peaking at exact Z = rim_h
    r_outer_top = np.array([np.interp(z_arch_base, z_out, r_out_grid[:, j]) for j in range(nt)])
    r_inner_top = np.full(nt, r_saucer_inner + (z_arch_base - floor_t) * flare_tan, dtype=np.float64)
    r_inner_top = np.minimum(r_inner_top, r_outer_top - 0.6)

    r_mid = 0.5 * (r_outer_top + r_inner_top)
    half_w = 0.5 * (r_outer_top - r_inner_top)
    arch_h = rim_h - z_arch_base
    for gamma in (0.0, 0.25 * math.pi, 0.5 * math.pi, 0.75 * math.pi, math.pi):
        z_a = rim_h if abs(gamma - 0.5 * math.pi) < 1e-9 else (z_arch_base + arch_h * math.sin(gamma))
        r_a = r_mid + half_w * math.cos(gamma)
        rings.append(mb.add_polar_ring(r_a, theta_vals, z_a))

    # 3. Inner flared wall descending to inner floor edge (r_saucer_inner, floor_t)
    n_in_wall = 16
    z_in = np.linspace(z_arch_base, floor_t, n_in_wall, dtype=np.float64)[1:]
    for zv in z_in:
        r_v = r_saucer_inner + (zv - floor_t) * flare_tan
        rings.append(mb.add_polar_ring(r_v, theta_vals, float(zv)))

    # 4. Inner floor radial rings with raised drainage ribs so the pot sits above water
    n_floor_rings = 22
    r_floor_vals = np.linspace(r_saucer_inner, 0.06 * r_saucer_inner, n_floor_rings, dtype=np.float64)[1:]
    n_ribs = 8
    rib_ang_profile = np.maximum(0.0, np.cos(float(n_ribs) * theta_vals)) ** 2

    for rv in r_floor_vals:
        if ribs_h > 1e-4:
            u_rad = np.clip((rv - 0.16 * r_saucer_inner) / max(0.70 * r_saucer_inner, 1e-6), 0.0, 1.0)
            rib_env = math.sin(math.pi * float(u_rad)) ** 2
            z_ring = floor_t + ribs_h * rib_env * rib_ang_profile
        else:
            z_ring = floor_t
        rings.append(mb.add_polar_ring(rv, theta_vals, z_ring))

    mb.add_tube_grid(rings, reverse=False)

    # Bottom flat cap at Z = 0 (-Z normal) & inner floor center fan (+Z normal)
    bot_center = mb.add_vertex(0.0, 0.0, 0.0)
    mb.add_disk_fan(bot_center, rings[0], normal_up=False)

    top_center = mb.add_vertex(0.0, 0.0, floor_t)
    mb.add_disk_fan(top_center, rings[-1], normal_up=True)

    return mb.build()

# ===========================================================================
# MODULE: vase_studio.printability
# ===========================================================================

"""Printability, overhang, bed-fit, and filament weight analysis for Orca Vase Studio."""

pass  # [bundled] hoisted __future__ import

import math
from typing import Any

try:
    import numpy as np
except ModuleNotFoundError:
    import os as _os
    from pathlib import Path as _Path
    import sys as _sys

    if _sys.platform == "win32":
        _appdata = _os.environ.get("APPDATA", "").strip()
        _orca_base = _Path(_appdata) / "OrcaSlicer" if _appdata else _Path.home() / "AppData" / "Roaming" / "OrcaSlicer"
    elif _sys.platform == "darwin":
        _orca_base = _Path.home() / "Library" / "Application Support" / "OrcaSlicer"
    else:
        _xdg = _os.environ.get("XDG_CONFIG_HOME", "").strip()
        _orca_base = (_Path(_xdg) if _xdg else (_Path.home() / ".config")) / "OrcaSlicer"

    _orca_pkg_dir = str(_orca_base / "python" / "packages" / f"cp{_sys.version_info.major}{_sys.version_info.minor}")
    if _orca_pkg_dir not in _sys.path:
        _sys.path.insert(0, _orca_pkg_dir)
    import numpy as np

pass  # [bundled] resolved intra-package import
pass  # [bundled] resolved intra-package import

PLA_DENSITY_G_CM3 = 1.24


def _ctx_float(ctx: dict[str, Any], key: str, default: float, lo: float, hi: float) -> float:
    val = ctx.get(key, default)
    if isinstance(val, (list, tuple)) and len(val) > 0:
        val = val[0]
    if isinstance(val, str):
        val = val.strip().rstrip("%mM ").strip()
    try:
        f = float(val)
    except (TypeError, ValueError):
        return default
    if not math.isfinite(f) or f <= 0.0:
        return default
    return max(lo, min(hi, f))


def analyze_printability(
    mesh: MeshData,
    params: dict[str, Any],
    host_context: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Analyze a generated mesh for overhangs, bed bounds, spiral vase gap risk, and PLA usage."""
    p = normalize_params(params)
    ctx = host_context if isinstance(host_context, dict) else {}

    bed_x = _ctx_float(ctx, "bed_x", 220.0, 50.0, 2000.0)
    bed_y = _ctx_float(ctx, "bed_y", 220.0, 50.0, 2000.0)
    max_z = _ctx_float(ctx, "max_z", 250.0, 50.0, 2000.0)
    nozzle_mm = _ctx_float(ctx, "nozzle_mm", 0.4, 0.15, 2.0)
    layer_h = _ctx_float(ctx, "layer_height_mm", 0.2, 0.04, 1.2)
    line_w = _ctx_float(ctx, "line_width_mm", 0.42, 0.15, 2.5)

    verts = np.asarray(mesh.vertices, dtype=np.float64)
    tris = np.asarray(mesh.triangles, dtype=np.int32)
    normals = np.asarray(mesh.face_normals, dtype=np.float64)
    tri_count = int(len(tris))

    size = mesh.bounds_mm.get("size", [0.0, 0.0, 0.0])
    dx = round(float(size[0]), 2)
    dy = round(float(size[1]), 2)
    dz = round(float(size[2]), 2)

    bed_shape = str(ctx.get("bed_shape") or "rectangular").strip().lower()
    if bed_shape == "circular":
        bed_diam = min(bed_x, bed_y)
        verts_xy_r = float(np.max(np.hypot(verts[:, 0], verts[:, 1]))) if len(verts) > 0 else 0.5 * max(dx, dy)
        fits_bed = bool(2.0 * verts_xy_r <= bed_diam + 1e-3 and max(dx, dy) <= bed_diam + 1e-3)
    else:
        fits_bed = bool(dx <= bed_x + 1e-3 and dy <= bed_y + 1e-3)
    fits_height = bool(dz <= max_z + 1e-3)

    if tri_count == 0 or len(verts) == 0:
        return {
            "max_overhang_deg": 0.0,
            "warning_faces_pct": 0.0,
            "critical_faces_pct": 0.0,
            "fits_bed": fits_bed,
            "fits_height": fits_height,
            "spiral_gap_risk": False,
            "estimated_weight_g": 0.0,
            "estimated_volume_cm3": 0.0,
            "dimensions_mm": [dx, dy, dz],
            "triangle_count": 0,
            "warnings": [],
        }

    v0 = verts[tris[:, 0]]
    v1 = verts[tris[:, 1]]
    v2 = verts[tris[:, 2]]
    face_areas = 0.5 * np.linalg.norm(np.cross(v1 - v0, v2 - v0), axis=1)

    face_z_max = np.maximum(np.maximum(v0[:, 2], v1[:, 2]), v2[:, 2])
    face_z_min = np.minimum(np.minimum(v0[:, 2], v1[:, 2]), v2[:, 2])
    nz = normals[:, 2]

    # Exclude flat bottom faces resting on bed Z == 0
    non_bed_mask = face_z_max > 1e-3

    # In spiral_vase mode, top cap and blind-drainage internal roof are unprinted slicing caps
    is_spiral = p["print_mode"] == "spiral_vase"
    if is_spiral:
        top_cap_mask = (face_z_min >= dz - 1e-2) & (nz > 0.999)
        eval_mask = non_bed_mask & (~top_cap_mask)
        if p["drainage"]["enabled"]:
            z_blind_cap = min(float(p["spiral_bottom_layers"]) * layer_h + 0.30, 0.34 * float(p["height_mm"]))
            blind_roof_mask = (face_z_max <= z_blind_cap + 0.08) & (nz < -0.999)
            eval_mask = eval_mask & (~blind_roof_mask)
    else:
        eval_mask = non_bed_mask

    downward_mask = eval_mask & (nz < -1e-4)
    overhang_deg = np.zeros(tri_count, dtype=np.float64)
    if np.any(downward_mask):
        overhang_deg[downward_mask] = np.degrees(np.arcsin(np.clip(-nz[downward_mask], 0.0, 1.0)))

    # Robust 99.8th area-weighted percentile avoids single microscopic facet spikes while catching real slopes;
    # still report true max on clean surfaces
    eval_areas = face_areas[eval_mask]
    total_eval_area = float(np.sum(eval_areas)) if eval_areas.size > 0 else 0.0

    max_overhang_deg = round(float(np.max(overhang_deg)), 1) if np.any(downward_mask) else 0.0
    if total_eval_area > 1e-6:
        warn_area = float(np.sum(face_areas[eval_mask & (overhang_deg > 45.0)]))
        crit_area = float(np.sum(face_areas[eval_mask & (overhang_deg > 55.0)]))
        warning_faces_pct = round(100.0 * warn_area / total_eval_area, 2)
        critical_faces_pct = round(100.0 * crit_area / total_eval_area, 2)
    else:
        warning_faces_pct = 0.0
        critical_faces_pct = 0.0

    # Spiral vase gap risk & realistic filament usage estimate
    eff_spiral_lw = float(p["spiral_line_width_mm"]) if p["auto_configure_slicer"] else line_w
    if is_spiral:
        horiz_step_mm = layer_h * math.tan(math.radians(min(max_overhang_deg, 84.0)))
        spiral_gap_risk = bool(
            (horiz_step_mm > 0.68 * eff_spiral_lw and warning_faces_pct > 0.25)
            or critical_faces_pct > 0.5
            or max_overhang_deg > 55.0
        )
        # Estimate actual printed shell volume (1 outer wall + bottom solid layers)
        bed_area_mm2 = float(np.sum(face_areas[~non_bed_mask]))
        wall_area_mm2 = total_eval_area
        bottom_h_mm = float(p["spiral_bottom_layers"]) * layer_h
        printed_vol_mm3 = wall_area_mm2 * eff_spiral_lw + bed_area_mm2 * bottom_h_mm
        est_vol_cm3 = max(0.5, min(float(mesh.volume_cm3), printed_vol_mm3 / 1000.0))
    else:
        spiral_gap_risk = False
        est_vol_cm3 = max(0.5, float(mesh.volume_cm3))

    est_vol_cm3 = round(est_vol_cm3, 2)
    est_weight_g = round(est_vol_cm3 * PLA_DENSITY_G_CM3, 1)

    warnings: list[dict[str, str]] = []

    if not fits_bed:
        warnings.append({
            "code": "BED_OVERFLOW",
            "pt": f"Dimensoes XY ({dx:.1f} x {dy:.1f} mm) excedem a mesa ({bed_x:.0f} x {bed_y:.0f} mm).",
            "en": f"XY dimensions ({dx:.1f} x {dy:.1f} mm) exceed build plate ({bed_x:.0f} x {bed_y:.0f} mm).",
        })

    if not fits_height:
        warnings.append({
            "code": "HEIGHT_OVERFLOW",
            "pt": f"Altura ({dz:.1f} mm) excede o limite Z da impressora ({max_z:.0f} mm).",
            "en": f"Height ({dz:.1f} mm) exceeds printer Z limit ({max_z:.0f} mm).",
        })

    g = p["textures"]["geometric"]
    if g["enabled"] and g["pattern"] == "folded_petals":
        warnings.append({"code": "RIBBON_ASSEMBLY",
            "pt": "As fitas e o vaso são sólidos fechados sobrepostos. Confira a união na prévia fatiada. O volume de material inclui as sobreposições.",
            "en": "Ribbons and cup are overlapping closed solids. Inspect their union in the sliced preview. Material volume includes overlaps."})

    if g["enabled"] and g["pattern"] == "folded_petals" and (critical_faces_pct > 0.5 or max_overhang_deg > 55.0):
        warnings.append({"code": "CRITICAL_RIBBON_OVERHANG",
            "pt": "As fitas enroladas têm overhangs acentuados. Confira a prévia fatiada e ajuste curvatura, resfriamento ou suportes conforme necessário.",
            "en": "Curled ribbons have steep overhangs. Inspect the sliced preview and adjust curl, cooling or supports as needed."})
    elif critical_faces_pct > 0.5 or max_overhang_deg > 55.0:
        warnings.append({
            "code": "CRITICAL_OVERHANG",
            "pt": (
                f"Overhang critico de {max_overhang_deg:.1f}° ({critical_faces_pct:.1f}% da parede > 55°). "
                "Ative 'Limitar Overhang Automaticamente' ou reduza a profundidade das texturas."
            ),
            "en": (
                f"Critical overhang of {max_overhang_deg:.1f}° ({critical_faces_pct:.1f}% of wall > 55°). "
                "Enable 'Auto-Clamp Overhang' or reduce texture depth."
            ),
        })
    elif warning_faces_pct > 1.0 or max_overhang_deg > 45.0:
        warnings.append({
            "code": "MODERATE_OVERHANG",
            "pt": f"Overhang moderado de {max_overhang_deg:.1f}° ({warning_faces_pct:.1f}% > 45°). Use boa ventilacao de camada.",
            "en": f"Moderate overhang of {max_overhang_deg:.1f}° ({warning_faces_pct:.1f}% > 45°). Ensure strong part cooling.",
        })

    if spiral_gap_risk:
        warnings.append({
            "code": "SPIRAL_GAP_RISK",
            "pt": (
                f"Risco de frestas no Modo Vaso Espiral (passo lateral > largura de linha {eff_spiral_lw:.2f} mm). "
                "Aumente a largura da parede espiral, reduza altura de camada ou mude para Parede Dupla."
            ),
            "en": (
                f"Gap risk in Spiral Vase mode (stepover exceeds {eff_spiral_lw:.2f} mm line width). "
                "Increase spiral line width, lower layer height, or switch to Shelled Hollow mode."
            ),
        })

    if is_spiral and eff_spiral_lw > 2.0 * nozzle_mm + 1e-4:
        warnings.append({
            "code": "LINE_WIDTH_HIGH",
            "pt": f"Largura espiral ({eff_spiral_lw:.2f} mm) acima de 2x o bico ({nozzle_mm:.2f} mm).",
            "en": f"Spiral line width ({eff_spiral_lw:.2f} mm) exceeds 2x nozzle diameter ({nozzle_mm:.2f} mm).",
        })

    if (not is_spiral) and float(p["wall_thickness_mm"]) < 2.0 * line_w - 1e-4:
        warnings.append({
            "code": "THIN_SHELL_WALL",
            "pt": f"Espessura da parede ({p['wall_thickness_mm']:.2f} mm) muito fina para perimetros duplos ({2.0 * line_w:.2f} mm).",
            "en": f"Wall thickness ({p['wall_thickness_mm']:.2f} mm) is thin for dual perimeters ({2.0 * line_w:.2f} mm).",
        })

    min_foot = max(1.0, min(dx, dy))
    if dz / min_foot > 3.2:
        warnings.append({
            "code": "TALL_SLENDER_RATIO",
            "pt": "Proporcao alta e estreita — considere adicionar Brim no OrcaSlicer para aderencia extra.",
            "en": "Tall slender aspect ratio — consider enabling a Brim in OrcaSlicer for extra bed adhesion.",
        })

    return {
        "max_overhang_deg": max_overhang_deg,
        "warning_faces_pct": warning_faces_pct,
        "critical_faces_pct": critical_faces_pct,
        "fits_bed": fits_bed,
        "fits_height": fits_height,
        "spiral_gap_risk": spiral_gap_risk,
        "estimated_weight_g": est_weight_g,
        "estimated_volume_cm3": est_vol_cm3,
        "dimensions_mm": [dx, dy, dz],
        "triangle_count": tri_count,
        "warnings": warnings,
    }

# ===========================================================================
# MODULE: vase_studio.exporters
# ===========================================================================

"""Binary STL and OrcaSlicer 2.5.1 3MF project exporters for Orca Vase Studio."""

pass  # [bundled] hoisted __future__ import

import datetime as _dt
import json
import math
import struct
import uuid
import zipfile
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape as _xml_escape

import numpy as np

_STL_RECORD_DTYPE = np.dtype(
    [
        ("normal", "<f4", (3,)),
        ("v0", "<f4", (3,)),
        ("v1", "<f4", (3,)),
        ("v2", "<f4", (3,)),
        ("attr", "<u2"),
    ]
)

_CONTENT_TYPES_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
 <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
 <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>
 <Default Extension="config" ContentType="text/xml"/>
 <Default Extension="png" ContentType="image/png"/>
 <Default Extension="json" ContentType="application/json"/>
</Types>
"""

_RELS_XML = """<?xml version="1.0" encoding="UTF-8"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>
</Relationships>
"""


def _extract_mesh_arrays(mesh: Any) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Extract validated (vertices, triangles, face_normals) arrays from duck-typed MeshData."""
    vertices = np.asarray(mesh.vertices, dtype=np.float32)
    if vertices.ndim != 2 or vertices.shape[1] != 3:
        raise ValueError(f"Expected vertices shape (V, 3), got {vertices.shape!r}")
    vertices = np.nan_to_num(vertices, nan=0.0, posinf=0.0, neginf=0.0).astype(np.float32, copy=False)

    triangles = np.asarray(mesh.triangles, dtype=np.int32)
    if triangles.size == 0:
        triangles = np.zeros((0, 3), dtype=np.int32)
    elif triangles.ndim != 2 or triangles.shape[1] != 3:
        raise ValueError(f"Expected triangles shape (F, 3), got {triangles.shape!r}")

    num_tris = triangles.shape[0]
    raw_normals = getattr(mesh, "face_normals", None)
    if (
        raw_normals is not None
        and np.asarray(raw_normals).shape == (num_tris, 3)
        and np.all(np.isfinite(raw_normals))
    ):
        normals = np.asarray(raw_normals, dtype=np.float32)
    elif num_tris > 0:
        tris_xyz = vertices[triangles]
        e1 = tris_xyz[:, 1, :] - tris_xyz[:, 0, :]
        e2 = tris_xyz[:, 2, :] - tris_xyz[:, 0, :]
        cross = np.cross(e1, e2)
        lengths = np.linalg.norm(cross, axis=1, keepdims=True)
        safe_lengths = np.where(lengths > 1e-12, lengths, 1.0)
        normals = (cross / safe_lengths).astype(np.float32)
        normals = np.where(lengths > 1e-12, normals, np.array([[0.0, 0.0, 1.0]], dtype=np.float32))
    else:
        normals = np.zeros((0, 3), dtype=np.float32)

    return vertices, triangles, normals


def _mesh_xy_extents(mesh: Any, vertices: np.ndarray | None = None) -> tuple[float, float]:
    """Return (width_x_mm, depth_y_mm) of a mesh from bounds_mm or vertices."""
    bounds = getattr(mesh, "bounds_mm", None)
    if isinstance(bounds, dict):
        size = bounds.get("size")
        if isinstance(size, (list, tuple)) and len(size) >= 2:
            return max(float(size[0]), 1.0), max(float(size[1]), 1.0)
        bmin = bounds.get("min")
        bmax = bounds.get("max")
        if isinstance(bmin, (list, tuple)) and isinstance(bmax, (list, tuple)) and len(bmin) >= 2 and len(bmax) >= 2:
            return max(float(bmax[0]) - float(bmin[0]), 1.0), max(float(bmax[1]) - float(bmin[1]), 1.0)
    verts = vertices if vertices is not None else np.asarray(mesh.vertices, dtype=np.float32)
    if verts.shape[0] == 0:
        return 10.0, 10.0
    dx = float(np.max(verts[:, 0]) - np.min(verts[:, 0]))
    dy = float(np.max(verts[:, 1]) - np.min(verts[:, 1]))
    return max(dx, 1.0), max(dy, 1.0)


def _resolve_bed_dimensions(host_config: dict | None) -> tuple[float, float]:
    """Extract (bed_x, bed_y) in mm from host_config with 220x220 fallback."""
    bed_x = 220.0
    bed_y = 220.0
    if isinstance(host_config, dict):
        if "bed_x" in host_config:
            try:
                bed_x = max(float(host_config["bed_x"]), 60.0)
            except (TypeError, ValueError):
                pass
        if "bed_y" in host_config:
            try:
                bed_y = max(float(host_config["bed_y"]), 60.0)
            except (TypeError, ValueError):
                pass
        printer = host_config.get("printer")
        if isinstance(printer, dict):
            if "bed_x" in printer and "bed_x" not in host_config:
                try:
                    bed_x = max(float(printer["bed_x"]), 60.0)
                except (TypeError, ValueError):
                    pass
            if "bed_y" in printer and "bed_y" not in host_config:
                try:
                    bed_y = max(float(printer["bed_y"]), 60.0)
                except (TypeError, ValueError):
                    pass
    return bed_x, bed_y


def _positions_overlap(
    positions: list[tuple[float, float, float]],
    extents: list[tuple[float, float]],
    min_clearance_mm: float = 3.0,
) -> bool:
    """Return True if any two items overlap on the XY build plate."""
    n = len(positions)
    for i in range(n):
        xi, yi, _ = positions[i]
        wxi, wyi = extents[i]
        for j in range(i + 1, n):
            xj, yj, _ = positions[j]
            wxj, wyj = extents[j]
            overlap_x = abs(xi - xj) < (0.5 * (wxi + wxj) + min_clearance_mm)
            overlap_y = abs(yi - yj) < (0.5 * (wyi + wyj) + min_clearance_mm)
            if overlap_x and overlap_y:
                return True
    return False


def _arrange_items_on_bed(
    extents: list[tuple[float, float]],
    z_offsets: list[float],
    bed_x: float,
    bed_y: float,
    gap_mm: float = 10.0,
) -> list[tuple[float, float, float]]:
    """Arrange 1 or more items cleanly around the bed center without XY overlap."""
    cx = bed_x * 0.5
    cy = bed_y * 0.5
    count = len(extents)
    if count == 0:
        return []
    if count == 1:
        return [(cx, cy, z_offsets[0])]

    if count == 2:
        (w0, d0), (w1, d1) = extents
        total_w = w0 + gap_mm + w1
        if total_w <= bed_x - 8.0:
            left_edge = cx - 0.5 * total_w
            x0 = left_edge + 0.5 * w0
            x1 = left_edge + w0 + gap_mm + 0.5 * w1
            return [(x0, cy, z_offsets[0]), (x1, cy, z_offsets[1])]

        # Place along the bed diagonal when side-by-side exceeds X width
        r0 = 0.5 * max(w0, d0)
        r1 = 0.5 * max(w1, d1)
        diag_sep = r0 + r1 + gap_mm
        step = diag_sep / math.sqrt(2.0)
        half_step = 0.5 * step
        x0 = max(r0 + 2.0, cx - half_step)
        y0 = max(r0 + 2.0, cy - half_step)
        x1 = min(bed_x - r1 - 2.0, cx + half_step)
        y1 = min(bed_y - r1 - 2.0, cy + half_step)
        if math.hypot(x1 - x0, y1 - y0) >= (r0 + r1 + 2.0):
            return [(x0, y0, z_offsets[0]), (x1, y1, z_offsets[1])]
        # If combined radii exceed diagonal bed size, still place cleanly separated
        return [(cx - half_step, cy - half_step, z_offsets[0]), (cx + half_step, cy + half_step, z_offsets[1])]

    # General grid/row layout for 3+ items
    total_w = sum(w for w, _ in extents) + gap_mm * (count - 1)
    cursor_x = cx - 0.5 * total_w
    placed: list[tuple[float, float, float]] = []
    for idx, (w, _) in enumerate(extents):
        px = cursor_x + 0.5 * w
        placed.append((px, cy, z_offsets[idx]))
        cursor_x += w + gap_mm
    return placed


def _build_project_settings_dict(params: dict | None, host_config: dict | None) -> dict[str, Any]:
    """Merge host project settings with print-mode overrides for OrcaSlicer 2.5.1."""
    merged: dict[str, Any] = {}
    if isinstance(host_config, dict):
        raw_ps = host_config.get("project_settings")
        if isinstance(raw_ps, dict):
            merged.update(raw_ps)

    p = params if isinstance(params, dict) else {}
    print_mode = str(p.get("print_mode", "spiral_vase")).strip().lower()

    if print_mode == "shelled_hollow":
        wall_thickness = max(0.8, float(p.get("wall_thickness_mm", 2.2)))
        bottom_thickness = max(1.0, float(p.get("bottom_thickness_mm", 3.2)))
        merged["spiral_mode"] = "0"
        merged["spiral_mode_smooth"] = "0"
        if str(merged.get("wall_loops", "")).strip() in ("", "0", "1"):
            merged["wall_loops"] = str(max(2, min(6, int(round(wall_thickness / 0.84)))))
        if str(merged.get("top_shell_layers", "")).strip() in ("", "0"):
            merged["top_shell_layers"] = "4"
        if str(merged.get("bottom_shell_layers", "")).strip() in ("", "0"):
            merged["bottom_shell_layers"] = str(max(3, int(round(bottom_thickness / 0.20))))
        if str(merged.get("sparse_infill_density", "")).strip() in ("", "0", "0%"):
            merged["sparse_infill_density"] = "15%"
    else:
        spiral_smooth = bool(p.get("spiral_smooth", True))
        spiral_bottom_layers = max(2, min(20, int(round(float(p.get("spiral_bottom_layers", 5))))))
        spiral_line_width = max(0.30, min(1.50, float(p.get("spiral_line_width_mm", 0.65))))
        merged["spiral_mode"] = "1"
        merged["spiral_mode_smooth"] = "1" if spiral_smooth else "0"
        merged["wall_loops"] = "1"
        merged["top_shell_layers"] = "0"
        merged["sparse_infill_density"] = "0%"
        merged["bottom_shell_layers"] = str(spiral_bottom_layers)
        merged["outer_wall_line_width"] = f"{spiral_line_width:.2f}"

    return merged


def write_binary_stl(path: str | Path, mesh: Any, header_name: str = "OrcaVaseStudio") -> Path:
    """Write a duck-typed MeshData object to a standard little-endian binary STL file.

    Binary layout: 80-byte ASCII header + uint32 triangle count + F * 50-byte facet records.
    """
    out_path = Path(path)
    if not out_path.parent.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)

    vertices, triangles, normals = _extract_mesh_arrays(mesh)
    num_triangles = int(triangles.shape[0])

    clean_header = str(header_name or "OrcaVaseStudio").strip() or "OrcaVaseStudio"
    if clean_header.lower().startswith("solid"):
        clean_header = f"Orca_{clean_header}"
    header_text = f"{clean_header} - Orca Vase Studio Binary STL"
    header_bytes = header_text.encode("ascii", errors="replace")[:80].ljust(80, b"\x00")

    records = np.zeros(num_triangles, dtype=_STL_RECORD_DTYPE)
    if num_triangles > 0:
        tris_xyz = vertices[triangles]
        records["normal"] = normals.astype("<f4", copy=False)
        records["v0"] = tris_xyz[:, 0, :].astype("<f4", copy=False)
        records["v1"] = tris_xyz[:, 1, :].astype("<f4", copy=False)
        records["v2"] = tris_xyz[:, 2, :].astype("<f4", copy=False)
        records["attr"] = 0

    with open(out_path, "wb") as fh:
        fh.write(header_bytes)
        fh.write(struct.pack("<I", num_triangles))
        if num_triangles > 0:
            fh.write(records.tobytes())

    return out_path


def write_orca_3mf(
    path: str | Path,
    items: list[tuple[str, Any, tuple[float, float, float]]],
    params: dict,
    host_config: dict | None = None,
) -> Path:
    """Write an OrcaSlicer 2.5.1 compatible .3mf project archive with meshes and slicer settings."""
    if not items:
        raise ValueError("write_orca_3mf requires at least one item in 'items'.")

    out_path = Path(path)
    if not out_path.parent.exists():
        out_path.parent.mkdir(parents=True, exist_ok=True)

    bed_x, bed_y = _resolve_bed_dimensions(host_config)
    cx, cy = bed_x * 0.5, bed_y * 0.5

    parsed_items: list[tuple[str, np.ndarray, np.ndarray, tuple[float, float]]] = []
    raw_positions: list[tuple[float, float, float] | None] = []
    z_offsets: list[float] = []

    for idx, entry in enumerate(items):
        if len(entry) == 2:
            raw_name, mesh = entry  # type: ignore[misc]
            raw_pos = None
        elif len(entry) >= 3:
            raw_name, mesh, raw_pos = entry[0], entry[1], entry[2]
        else:
            raise ValueError(f"Invalid item tuple at index {idx}: {entry!r}")

        item_name = str(raw_name or f"Object_{idx + 1}").strip() or f"Object_{idx + 1}"
        vertices, triangles, _ = _extract_mesh_arrays(mesh)
        ext = _mesh_xy_extents(mesh, vertices)
        parsed_items.append((item_name, vertices, triangles, ext))

        if raw_pos is None:
            raw_positions.append(None)
            z_offsets.append(0.0)
        else:
            px, py, pz = float(raw_pos[0]), float(raw_pos[1]), float(raw_pos[2])
            raw_positions.append((px, py, pz))
            z_offsets.append(pz)

    extents_list = [it[3] for it in parsed_items]
    if any(pos is None for pos in raw_positions):
        if len(parsed_items) == 1:
            final_positions = [(cx, cy, z_offsets[0])]
        else:
            final_positions = _arrange_items_on_bed(extents_list, z_offsets, bed_x, bed_y, gap_mm=10.0)
    else:
        concrete_positions = [pos for pos in raw_positions if pos is not None]
        if len(concrete_positions) >= 2 and _positions_overlap(concrete_positions, extents_list, min_clearance_mm=3.0):
            final_positions = _arrange_items_on_bed(extents_list, z_offsets, bed_x, bed_y, gap_mm=10.0)
        else:
            final_positions = concrete_positions

    title = str((params or {}).get("name") or parsed_items[0][0] or "Orca Vase Studio").strip()
    escaped_title = _xml_escape(title, {'"': "&quot;"})
    today_iso = _dt.date.today().isoformat()
    ns_seed = uuid.UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")
    build_uuid = str(uuid.uuid5(ns_seed, f"orca-vase-build-{title}"))

    object_blocks: list[str] = []
    build_items_xml: list[str] = []
    model_settings_objects: list[str] = []
    model_settings_instances: list[str] = []
    model_settings_assemble: list[str] = []

    for idx, (item_name, vertices, triangles, _) in enumerate(parsed_items):
        obj_id = idx + 1
        tx, ty, tz = final_positions[idx]
        esc_name = _xml_escape(item_name, {'"': "&quot;"})
        obj_uuid = str(uuid.uuid5(ns_seed, f"orca-vase-obj-{obj_id}-{item_name}"))
        item_uuid = str(uuid.uuid5(ns_seed, f"orca-vase-item-{obj_id}-{item_name}"))

        verts_py = vertices.tolist()
        tris_py = triangles.tolist()

        vertex_lines = "\n".join(
            f'     <vertex x="{vx:.5f}" y="{vy:.5f}" z="{vz:.5f}"/>'
            for vx, vy, vz in verts_py
        )
        triangle_lines = "\n".join(
            f'     <triangle v1="{v1}" v2="{v2}" v3="{v3}"/>'
            for v1, v2, v3 in tris_py
        )

        object_blocks.append(
            f'  <object id="{obj_id}" p:UUID="{obj_uuid}" name="{esc_name}" type="model">\n'
            f"   <mesh>\n"
            f"    <vertices>\n"
            f"{vertex_lines}\n"
            f"    </vertices>\n"
            f"    <triangles>\n"
            f"{triangle_lines}\n"
            f"    </triangles>\n"
            f"   </mesh>\n"
            f"  </object>"
        )

        transform_3x4 = f"1 0 0 0 1 0 0 0 1 {tx:.4f} {ty:.4f} {tz:.4f}"
        build_items_xml.append(
            f'  <item objectid="{obj_id}" p:UUID="{item_uuid}" transform="{transform_3x4}" printable="1"/>'
        )

        model_settings_objects.append(
            f'  <object id="{obj_id}">\n'
            f'    <metadata key="name" value="{esc_name}"/>\n'
            f'    <metadata key="extruder" value="1"/>\n'
            f'    <part id="1" subtype="normal_part">\n'
            f'      <metadata key="name" value="{esc_name}"/>\n'
            f'      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
            f'      <mesh_stat edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n'
            f"    </part>\n"
            f"  </object>"
        )
        model_settings_instances.append(
            f"    <model_instance>\n"
            f'      <metadata key="object_id" value="{obj_id}"/>\n'
            f'      <metadata key="instance_id" value="0"/>\n'
            f'      <metadata key="identify_id" value="{100 + obj_id}"/>\n'
            f"    </model_instance>"
        )
        model_settings_assemble.append(
            f'    <assemble_item object_id="{obj_id}" instance_id="0" transform="{transform_3x4}" offset="0 0 0"/>'
        )

    model_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<model unit="millimeter" xml:lang="en-US" '
        'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
        'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
        'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" '
        'requiredextensions="p">\n'
        ' <metadata name="Application">OrcaSlicer-2.5.1</metadata>\n'
        ' <metadata name="OrcaSlicer">2.5.1</metadata>\n'
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
        f' <metadata name="Title">{escaped_title}</metadata>\n'
        f' <metadata name="CreationDate">{today_iso}</metadata>\n'
        " <resources>\n"
        + "\n".join(object_blocks)
        + "\n </resources>\n"
        + f' <build p:UUID="{build_uuid}">\n'
        + "\n".join(build_items_xml)
        + "\n </build>\n"
        "</model>\n"
    )

    model_settings_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        "<config>\n"
        + "\n".join(model_settings_objects)
        + "\n  <plate>\n"
        '    <metadata key="plater_id" value="1"/>\n'
        '    <metadata key="plater_name" value=""/>\n'
        '    <metadata key="locked" value="false"/>\n'
        + "\n".join(model_settings_instances)
        + "\n  </plate>\n"
        "  <assemble>\n"
        + "\n".join(model_settings_assemble)
        + "\n  </assemble>\n"
        "</config>\n"
    )

    project_settings = _build_project_settings_dict(params, host_config)
    project_settings_json = json.dumps(project_settings, indent=2, ensure_ascii=False)

    with zipfile.ZipFile(out_path, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        zf.writestr("[Content_Types].xml", _CONTENT_TYPES_XML)
        zf.writestr("_rels/.rels", _RELS_XML)
        zf.writestr("3D/3dmodel.model", model_xml)
        zf.writestr("Metadata/model_settings.config", model_settings_xml)
        zf.writestr("Metadata/project_settings.config", project_settings_json)

    return out_path

# ===========================================================================
# MODULE: vase_studio.presets_catalog
# ===========================================================================

"""Curated built-in presets catalog, user preset storage, and smart printable randomizer."""

pass  # [bundled] hoisted __future__ import

import copy
import datetime as _dt
import json
import math
import random
import re
import uuid
from pathlib import Path
from typing import Any

_PRESETS_FALLBACK_DEFAULT_PARAMS: dict[str, Any] = {
    "name": "Ondas Organicas",
    "height_mm": 160.0,
    "base_diameter_mm": 76.0,
    "belly_diameter_mm": 110.0,
    "belly_height_ratio": 0.34,
    "waist_diameter_mm": 68.0,
    "waist_height_ratio": 0.68,
    "neck_diameter_mm": 82.0,
    "lip_flare_mm": 4.0,
    "lip_bevel_mm": 1.0,
    "polygon_sides": 0,
    "polygon_roundness": 0.35,
    "use_custom_profile": False,
    "profile_points": [
        [0.0, 38.0],
        [0.34, 55.0],
        [0.68, 34.0],
        [0.92, 41.0],
        [1.0, 45.0],
    ],
    "resolution_angular": 240,
    "resolution_vertical": 220,
    "bottom_fade_mm": 8.0,
    "top_fade_mm": 6.0,
    "global_twist_deg": 0.0,
    "textures": {
        "ribbed": {
            "enabled": False,
            "depth_mm": 2.6,
            "count": 32,
            "duty_cycle": 0.50,
            "sharpness": 0.35,
            "twist_deg": 60.0,
            "phase_deg": 0.0,
        },
        "waves": {
            "enabled": True,
            "depth_mm": 3.0,
            "vertical_wavelength_mm": 26.0,
            "angular_lobes": 6,
            "interference_mix": 0.45,
            "wave_skew": 0.0,
            "phase_deg": 0.0,
        },
        "origami": {
            "enabled": False,
            "depth_mm": 3.2,
            "cells_around": 12,
            "cells_vertical": 8,
            "crease_sharpness": 0.75,
            "stagger": 0.50,
        },
        "cellular": {
            "enabled": False,
            "depth_mm": 2.4,
            "scale_angular": 8,
            "scale_vertical_mm": 22.0,
            "ridge_mode": True,
            "octaves": 2,
            "seed": 42,
        },
    },
    "print_mode": "shelled_hollow",
    "stl_always_open_hollow": True,
    "auto_configure_slicer": True,
    "spiral_line_width_mm": 0.65,
    "spiral_bottom_layers": 5,
    "spiral_smooth": True,
    "wall_thickness_mm": 2.4,
    "bottom_thickness_mm": 3.2,
    "auto_clamp_overhang": False,
    "max_safe_overhang_deg": 48.0,
    "drainage": {
        "enabled": False,
        "hole_count": 4,
        "hole_diameter_mm": 8.0,
        "ring_radius_ratio": 0.48,
    },
    "saucer": {
        "clearance_mm": 8.0,
        "rim_height_mm": 22.0,
        "wall_thickness_mm": 2.4,
        "floor_thickness_mm": 2.6,
        "inner_ribs_height_mm": 2.0,
        "match_vase_texture": True,
    },
}


def _presets_clamp_float(val: Any, lo: float, hi: float, default: float) -> float:
    try:
        num = float(val)
        if not math.isfinite(num):
            return default
        return max(lo, min(hi, num))
    except (TypeError, ValueError):
        return default


def _presets_clamp_int(val: Any, lo: int, hi: int, default: int) -> int:
    try:
        num = int(round(float(val)))
        return max(lo, min(hi, num))
    except (TypeError, ValueError):
        return default


def _presets_to_bool(val: Any, default: bool) -> bool:
    if isinstance(val, bool):
        return val
    if isinstance(val, (int, float)):
        return bool(val) if math.isfinite(val) else default
    if isinstance(val, str):
        s = val.strip().lower()
        if s in ("true", "1", "yes", "on"):
            return True
        if s in ("false", "0", "no", "off", ""):
            return False
    return default


def _presets_deep_merge(dst: dict[str, Any], src: dict[str, Any]) -> None:
    for k, v in src.items():
        if isinstance(v, dict) and isinstance(dst.get(k), dict):
            _presets_deep_merge(dst[k], v)
        else:
            dst[k] = copy.deepcopy(v)


def _presets_fallback_normalize(raw: dict | None = None) -> dict[str, Any]:
    out = copy.deepcopy(_PRESETS_FALLBACK_DEFAULT_PARAMS)
    if isinstance(raw, dict):
        _presets_deep_merge(out, raw)

    out["name"] = str(out.get("name") or "Ondas Organicas").strip()[:100] or "Ondas Organicas"
    out["height_mm"] = _presets_clamp_float(out.get("height_mm"), 30.0, 500.0, 160.0)
    out["base_diameter_mm"] = _presets_clamp_float(out.get("base_diameter_mm"), 20.0, 450.0, 76.0)
    out["belly_diameter_mm"] = _presets_clamp_float(out.get("belly_diameter_mm"), 20.0, 450.0, 110.0)
    out["belly_height_ratio"] = _presets_clamp_float(out.get("belly_height_ratio"), 0.08, 0.85, 0.34)
    out["waist_diameter_mm"] = _presets_clamp_float(out.get("waist_diameter_mm"), 16.0, 450.0, 68.0)
    out["waist_height_ratio"] = _presets_clamp_float(out.get("waist_height_ratio"), 0.15, 0.92, 0.68)
    out["neck_diameter_mm"] = _presets_clamp_float(out.get("neck_diameter_mm"), 16.0, 450.0, 82.0)
    out["lip_flare_mm"] = _presets_clamp_float(out.get("lip_flare_mm"), -15.0, 25.0, 4.0)
    out["lip_bevel_mm"] = _presets_clamp_float(out.get("lip_bevel_mm"), 0.0, 4.0, 1.0)

    poly = _presets_clamp_int(out.get("polygon_sides"), 0, 24, 0)
    out["polygon_sides"] = 0 if poly < 3 else poly
    out["polygon_roundness"] = _presets_clamp_float(out.get("polygon_roundness"), 0.0, 1.0, 0.35)
    out["use_custom_profile"] = bool(out.get("use_custom_profile", False))

    pts_raw = out.get("profile_points")
    pts: list[list[float]] = []
    if isinstance(pts_raw, list):
        for item in pts_raw:
            if isinstance(item, (list, tuple)) and len(item) >= 2:
                zn = _presets_clamp_float(item[0], 0.0, 1.0, 0.0)
                rm = _presets_clamp_float(item[1], 8.0, 225.0, 38.0)
                pts.append([zn, rm])
    if len(pts) < 2:
        pts = copy.deepcopy(_PRESETS_FALLBACK_DEFAULT_PARAMS["profile_points"])
    pts.sort(key=lambda pair: pair[0])
    pts[0][0] = 0.0
    pts[-1][0] = 1.0
    out["profile_points"] = pts

    out["resolution_angular"] = _presets_clamp_int(out.get("resolution_angular"), 64, 360, 240)
    out["resolution_vertical"] = _presets_clamp_int(out.get("resolution_vertical"), 60, 400, 220)
    out["bottom_fade_mm"] = _presets_clamp_float(out.get("bottom_fade_mm"), 0.0, 60.0, 8.0)
    out["top_fade_mm"] = _presets_clamp_float(out.get("top_fade_mm"), 0.0, 60.0, 6.0)
    out["global_twist_deg"] = _presets_clamp_float(out.get("global_twist_deg"), -720.0, 720.0, 0.0)

    tex = out["textures"]
    rib = tex["ribbed"]
    rib["enabled"] = bool(rib.get("enabled", False))
    rib["depth_mm"] = _presets_clamp_float(rib.get("depth_mm"), -15.0, 15.0, 2.6)
    rib["count"] = _presets_clamp_int(rib.get("count"), 3, 180, 32)
    rib["duty_cycle"] = _presets_clamp_float(rib.get("duty_cycle"), 0.10, 0.90, 0.50)
    rib["sharpness"] = _presets_clamp_float(rib.get("sharpness"), 0.0, 1.0, 0.35)
    rib["twist_deg"] = _presets_clamp_float(rib.get("twist_deg"), -720.0, 720.0, 60.0)
    rib["phase_deg"] = _presets_clamp_float(rib.get("phase_deg"), 0.0, 360.0, 0.0)

    wav = tex["waves"]
    wav["enabled"] = bool(wav.get("enabled", True))
    wav["depth_mm"] = _presets_clamp_float(wav.get("depth_mm"), -15.0, 15.0, 3.0)
    wav["vertical_wavelength_mm"] = _presets_clamp_float(wav.get("vertical_wavelength_mm"), 4.0, 120.0, 26.0)
    wav["angular_lobes"] = _presets_clamp_int(wav.get("angular_lobes"), 0, 48, 6)
    wav["interference_mix"] = _presets_clamp_float(wav.get("interference_mix"), 0.0, 1.0, 0.45)
    wav["wave_skew"] = _presets_clamp_float(wav.get("wave_skew"), -0.8, 0.8, 0.0)
    wav["phase_deg"] = _presets_clamp_float(wav.get("phase_deg"), 0.0, 360.0, 0.0)

    ori = tex["origami"]
    ori["enabled"] = bool(ori.get("enabled", False))
    ori["depth_mm"] = _presets_clamp_float(ori.get("depth_mm"), -15.0, 15.0, 3.2)
    ori["cells_around"] = _presets_clamp_int(ori.get("cells_around"), 3, 60, 12)
    ori["cells_vertical"] = _presets_clamp_int(ori.get("cells_vertical"), 2, 50, 8)
    ori["crease_sharpness"] = _presets_clamp_float(ori.get("crease_sharpness"), 0.0, 1.0, 0.75)
    ori["stagger"] = _presets_clamp_float(ori.get("stagger"), 0.0, 1.0, 0.50)

    cel = tex["cellular"]
    cel["enabled"] = bool(cel.get("enabled", False))
    cel["depth_mm"] = _presets_clamp_float(cel.get("depth_mm"), -12.0, 12.0, 2.4)
    cel["scale_angular"] = _presets_clamp_int(cel.get("scale_angular"), 2, 40, 8)
    cel["scale_vertical_mm"] = _presets_clamp_float(cel.get("scale_vertical_mm"), 5.0, 100.0, 22.0)
    cel["ridge_mode"] = bool(cel.get("ridge_mode", True))
    cel["octaves"] = _presets_clamp_int(cel.get("octaves"), 1, 4, 2)
    cel["seed"] = _presets_clamp_int(cel.get("seed"), 1, 99999, 42)

    pm = str(out.get("print_mode", "shelled_hollow")).strip().lower()
    out["print_mode"] = pm if pm in ("spiral_vase", "shelled_hollow") else "shelled_hollow"
    out["stl_always_open_hollow"] = _presets_to_bool(out.get("stl_always_open_hollow"), True)
    out["auto_configure_slicer"] = _presets_to_bool(out.get("auto_configure_slicer"), True)
    out["spiral_line_width_mm"] = _presets_clamp_float(out.get("spiral_line_width_mm"), 0.40, 1.20, 0.65)
    out["spiral_bottom_layers"] = _presets_clamp_int(out.get("spiral_bottom_layers"), 2, 15, 5)
    out["spiral_smooth"] = _presets_to_bool(out.get("spiral_smooth"), True)
    out["wall_thickness_mm"] = _presets_clamp_float(out.get("wall_thickness_mm"), 0.8, 25.0, 2.4)
    out["bottom_thickness_mm"] = _presets_clamp_float(out.get("bottom_thickness_mm"), 1.0, 25.0, 3.2)
    out["auto_clamp_overhang"] = _presets_to_bool(out.get("auto_clamp_overhang"), False)
    out["max_safe_overhang_deg"] = _presets_clamp_float(out.get("max_safe_overhang_deg"), 35.0, 65.0, 48.0)

    drn = out["drainage"]
    drn["enabled"] = bool(drn.get("enabled", False))
    drn["hole_count"] = _presets_clamp_int(drn.get("hole_count"), 1, 9, 4)
    drn["hole_diameter_mm"] = _presets_clamp_float(drn.get("hole_diameter_mm"), 3.0, 20.0, 8.0)
    drn["ring_radius_ratio"] = _presets_clamp_float(drn.get("ring_radius_ratio"), 0.0, 0.68, 0.48)

    scr = out["saucer"]
    scr["clearance_mm"] = _presets_clamp_float(scr.get("clearance_mm"), 3.0, 25.0, 8.0)
    scr["rim_height_mm"] = _presets_clamp_float(scr.get("rim_height_mm"), 10.0, 60.0, 22.0)
    scr["wall_thickness_mm"] = _presets_clamp_float(scr.get("wall_thickness_mm"), 1.2, 5.0, 2.4)
    scr["floor_thickness_mm"] = _presets_clamp_float(scr.get("floor_thickness_mm"), 1.2, 6.0, 2.6)
    scr["inner_ribs_height_mm"] = _presets_clamp_float(scr.get("inner_ribs_height_mm"), 0.0, 6.0, 2.0)
    scr["match_vase_texture"] = bool(scr.get("match_vase_texture", True))

    return out


try:
    pass  # [bundled] resolved intra-package import

    pass
except (ImportError, KeyError, ValueError):
    pass

if "DEFAULT_PARAMS" not in globals() or "normalize_params" not in globals():
    DEFAULT_PARAMS = _PRESETS_FALLBACK_DEFAULT_PARAMS
    normalize_params = _presets_fallback_normalize


_USER_PRESETS_FILENAME = "user_presets.json"


def _make_preset_params(overrides: dict[str, Any]) -> dict[str, Any]:
    """Build a clean preset parameter dictionary starting with all textures disabled unless specified."""
    base = copy.deepcopy(DEFAULT_PARAMS)
    for t_cfg in base["textures"].values():
        t_cfg["enabled"] = False
    _presets_deep_merge(base, overrides)
    return normalize_params(base)


BUILTIN_PRESETS: list[dict[str, Any]] = [
    {
        "id": "ondas_organicas",
        "title_pt": "Ondas Orgânicas",
        "title_en": "Organic Waves",
        "category": "organic",
        "description_pt": "Ondulações contra-helicoidais fluidas inspiradas em dunas e correntes marinhas.",
        "description_en": "Flowing counter-helical ripples inspired by coastal dunes and ocean currents.",
        "params": _make_preset_params(
            {
                "name": "Ondas Orgânicas",
                "height_mm": 165.0,
                "base_diameter_mm": 76.0,
                "belly_diameter_mm": 112.0,
                "belly_height_ratio": 0.34,
                "waist_diameter_mm": 68.0,
                "waist_height_ratio": 0.68,
                "neck_diameter_mm": 82.0,
                "lip_flare_mm": 4.0,
                "bottom_fade_mm": 10.0,
                "top_fade_mm": 7.0,
                "global_twist_deg": 40.0,
                "textures": {
                    "waves": {
                        "enabled": True,
                        "depth_mm": 3.0,
                        "vertical_wavelength_mm": 26.0,
                        "angular_lobes": 6,
                        "interference_mix": 0.45,
                        "wave_skew": 0.15,
                        "phase_deg": 0.0,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.4,
                "bottom_thickness_mm": 3.2,
                "spiral_line_width_mm": 0.65,
                "spiral_bottom_layers": 5,
            }
        ),
    },
    {
        "id": "colunas_caneladas",
        "title_pt": "Colunas Caneladas",
        "title_en": "Architectural Fluted",
        "category": "architectural",
        "description_pt": "Caneluras verticais clássicas com espaçamento arquitetônico limpo e sombra marcada.",
        "description_en": "Crisp vertical architectural flutes with balanced flat fillets and clean shadow lines.",
        "params": _make_preset_params(
            {
                "name": "Colunas Caneladas",
                "height_mm": 190.0,
                "base_diameter_mm": 84.0,
                "belly_diameter_mm": 102.0,
                "belly_height_ratio": 0.40,
                "waist_diameter_mm": 88.0,
                "waist_height_ratio": 0.76,
                "neck_diameter_mm": 90.0,
                "lip_flare_mm": 3.0,
                "bottom_fade_mm": 9.0,
                "top_fade_mm": 8.0,
                "global_twist_deg": 0.0,
                "textures": {
                    "ribbed": {
                        "enabled": True,
                        "depth_mm": 2.5,
                        "count": 36,
                        "duty_cycle": 0.58,
                        "sharpness": 0.35,
                        "twist_deg": 0.0,
                        "phase_deg": 0.0,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.8,
                "bottom_thickness_mm": 3.6,
                "spiral_line_width_mm": 0.65,
                "spiral_bottom_layers": 5,
            }
        ),
    },
    {
        "id": "helice_escultural",
        "title_pt": "Hélice Escultural",
        "title_en": "Twisted Helix",
        "category": "sculptural",
        "description_pt": "Lâminas helicoidais contínuas combinadas com seção octogonal suavizada.",
        "description_en": "Sweeping helical fins paired with a softened octagonal cross-section.",
        "params": _make_preset_params(
            {
                "name": "Hélice Escultural",
                "height_mm": 185.0,
                "base_diameter_mm": 78.0,
                "belly_diameter_mm": 108.0,
                "belly_height_ratio": 0.36,
                "waist_diameter_mm": 72.0,
                "waist_height_ratio": 0.72,
                "neck_diameter_mm": 80.0,
                "lip_flare_mm": 3.5,
                "polygon_sides": 8,
                "polygon_roundness": 0.55,
                "bottom_fade_mm": 12.0,
                "top_fade_mm": 8.0,
                "global_twist_deg": 180.0,
                "textures": {
                    "ribbed": {
                        "enabled": True,
                        "depth_mm": 2.4,
                        "count": 16,
                        "duty_cycle": 0.65,
                        "sharpness": 0.55,
                        "twist_deg": 180.0,
                        "phase_deg": 0.0,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.4,
                "bottom_thickness_mm": 3.2,
                "spiral_line_width_mm": 0.68,
                "spiral_bottom_layers": 5,
            }
        ),
    },
    {
        "id": "origami_yoshimura",
        "title_pt": "Origami Yoshimura",
        "title_en": "Yoshimura Origami Diamond",
        "category": "geometric",
        "description_pt": "Dobragem geométrica em diamantes alternados estilo Yoshimura com vincos precisos.",
        "description_en": "Authentic staggered diamond origami facets with crisp Yoshimura paper creases.",
        "params": _make_preset_params(
            {
                "name": "Origami Yoshimura",
                "height_mm": 160.0,
                "base_diameter_mm": 82.0,
                "belly_diameter_mm": 104.0,
                "belly_height_ratio": 0.42,
                "waist_diameter_mm": 86.0,
                "waist_height_ratio": 0.76,
                "neck_diameter_mm": 84.0,
                "lip_flare_mm": 1.5,
                "bottom_fade_mm": 10.0,
                "top_fade_mm": 8.0,
                "global_twist_deg": 15.0,
                "textures": {
                    "origami": {
                        "enabled": True,
                        "depth_mm": 3.2,
                        "cells_around": 12,
                        "cells_vertical": 9,
                        "crease_sharpness": 0.82,
                        "stagger": 0.50,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.0,
                "bottom_thickness_mm": 3.0,
                "auto_clamp_overhang": True,
                "max_safe_overhang_deg": 48.0,
            }
        ),
    },
    {
        "id": "recife_celular",
        "title_pt": "Recife Celular",
        "title_en": "Cellular Coral",
        "category": "organic",
        "description_pt": "Veios orgânicos tridimensionais inspirados em corais marinhos e rocha vulcânica.",
        "description_en": "Three-dimensional ridged veins inspired by reef coral and carved volcanic stone.",
        "params": _make_preset_params(
            {
                "name": "Recife Celular",
                "height_mm": 150.0,
                "base_diameter_mm": 80.0,
                "belly_diameter_mm": 118.0,
                "belly_height_ratio": 0.38,
                "waist_diameter_mm": 76.0,
                "waist_height_ratio": 0.74,
                "neck_diameter_mm": 70.0,
                "lip_flare_mm": 2.5,
                "bottom_fade_mm": 10.0,
                "top_fade_mm": 8.0,
                "global_twist_deg": 24.0,
                "textures": {
                    "cellular": {
                        "enabled": True,
                        "depth_mm": 2.8,
                        "scale_angular": 9,
                        "scale_vertical_mm": 20.0,
                        "ridge_mode": True,
                        "octaves": 3,
                        "seed": 108,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.6,
                "bottom_thickness_mm": 3.4,
                "auto_clamp_overhang": True,
                "max_safe_overhang_deg": 48.0,
            }
        ),
    },
    {
        "id": "tulipa_minimalista",
        "title_pt": "Tulipa Minimalista",
        "title_en": "Minimalist Tulip",
        "category": "minimal",
        "description_pt": "Silhueta escandinava pura e serena com lábio suavemente aberto e parede espessa.",
        "description_en": "Pure Scandinavian silhouette with a serene waist and gently flared tulip rim.",
        "params": _make_preset_params(
            {
                "name": "Tulipa Minimalista",
                "height_mm": 175.0,
                "base_diameter_mm": 70.0,
                "belly_diameter_mm": 106.0,
                "belly_height_ratio": 0.28,
                "waist_diameter_mm": 58.0,
                "waist_height_ratio": 0.72,
                "neck_diameter_mm": 66.0,
                "lip_flare_mm": 6.0,
                "lip_bevel_mm": 1.4,
                "bottom_fade_mm": 8.0,
                "top_fade_mm": 6.0,
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.6,
                "bottom_thickness_mm": 3.4,
                "spiral_line_width_mm": 0.75,
                "spiral_bottom_layers": 6,
            }
        ),
    },
    {
        "id": "cachepo_botanico",
        "title_pt": "Cachepô Botânico + Pratinho",
        "title_en": "Botanical Planter + Saucer",
        "category": "garden",
        "description_pt": "Vaso estrutural oco com parede dupla, furos de drenagem reais e pratinho coletor.",
        "description_en": "Sturdy shelled hollow planter with real drainage tunnels and matching drip saucer.",
        "params": _make_preset_params(
            {
                "name": "Cachepô Botânico",
                "height_mm": 125.0,
                "base_diameter_mm": 112.0,
                "belly_diameter_mm": 132.0,
                "belly_height_ratio": 0.45,
                "waist_diameter_mm": 136.0,
                "waist_height_ratio": 0.78,
                "neck_diameter_mm": 138.0,
                "lip_flare_mm": 2.0,
                "lip_bevel_mm": 1.4,
                "bottom_fade_mm": 8.0,
                "top_fade_mm": 6.0,
                "textures": {
                    "ribbed": {
                        "enabled": True,
                        "depth_mm": 1.8,
                        "count": 42,
                        "duty_cycle": 0.62,
                        "sharpness": 0.25,
                        "twist_deg": 0.0,
                        "phase_deg": 0.0,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 3.2,
                "bottom_thickness_mm": 3.8,
                "drainage": {
                    "enabled": True,
                    "hole_count": 4,
                    "hole_diameter_mm": 8.0,
                    "ring_radius_ratio": 0.46,
                },
                "saucer": {
                    "clearance_mm": 8.0,
                    "rim_height_mm": 22.0,
                    "wall_thickness_mm": 2.4,
                    "floor_thickness_mm": 2.6,
                    "inner_ribs_height_mm": 2.0,
                    "match_vase_texture": True,
                },
            }
        ),
    },
    {
        "id": "ampulheta_hibrida",
        "title_pt": "Ampulheta Ondas & Frisos",
        "title_en": "Hourglass Wave-Ribbed Hybrid",
        "category": "sculptural",
        "description_pt": "Curva ampulheta de duplo bojo combinando micro-frisos torcidos sobre ondas suaves.",
        "description_en": "Dual-belly hourglass profile layering fine twisted ribs over gentle harmonic waves.",
        "params": _make_preset_params(
            {
                "name": "Ampulheta Ondas & Frisos",
                "height_mm": 175.0,
                "base_diameter_mm": 88.0,
                "belly_diameter_mm": 116.0,
                "belly_height_ratio": 0.24,
                "waist_diameter_mm": 68.0,
                "waist_height_ratio": 0.52,
                "neck_diameter_mm": 84.0,
                "lip_flare_mm": 4.0,
                "use_custom_profile": True,
                "profile_points": [
                    [0.0, 44.0],
                    [0.24, 58.0],
                    [0.52, 34.0],
                    [0.80, 51.0],
                    [0.93, 42.0],
                    [1.0, 46.0],
                ],
                "bottom_fade_mm": 10.0,
                "top_fade_mm": 7.0,
                "global_twist_deg": 35.0,
                "textures": {
                    "ribbed": {
                        "enabled": True,
                        "depth_mm": 1.6,
                        "count": 44,
                        "duty_cycle": 0.55,
                        "sharpness": 0.40,
                        "twist_deg": 45.0,
                        "phase_deg": 0.0,
                    },
                    "waves": {
                        "enabled": True,
                        "depth_mm": 2.1,
                        "vertical_wavelength_mm": 32.0,
                        "angular_lobes": 5,
                        "interference_mix": 0.50,
                        "wave_skew": 0.0,
                        "phase_deg": 0.0,
                    },
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.4,
                "bottom_thickness_mm": 3.2,
            }
        ),
    },
    {
        "id": "cristal_lowpoly",
        "title_pt": "Cristal Facetado Low-Poly",
        "title_en": "Low-Poly Geometric Crystal",
        "category": "geometric",
        "description_pt": "Prisma heptagonal lapidado com facetas angulares que capturam reflexos de seda.",
        "description_en": "Gem-cut heptagonal crystal facets designed to showcase silk and dual-color filaments.",
        "params": _make_preset_params(
            {
                "name": "Cristal Facetado Low-Poly",
                "height_mm": 168.0,
                "base_diameter_mm": 74.0,
                "belly_diameter_mm": 114.0,
                "belly_height_ratio": 0.38,
                "waist_diameter_mm": 78.0,
                "waist_height_ratio": 0.74,
                "neck_diameter_mm": 68.0,
                "lip_flare_mm": 1.0,
                "polygon_sides": 7,
                "polygon_roundness": 0.08,
                "bottom_fade_mm": 8.0,
                "top_fade_mm": 6.0,
                "global_twist_deg": 90.0,
                "textures": {
                    "origami": {
                        "enabled": True,
                        "depth_mm": 2.5,
                        "cells_around": 7,
                        "cells_vertical": 5,
                        "crease_sharpness": 0.92,
                        "stagger": 0.50,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 2.2,
                "bottom_thickness_mm": 3.0,
                "auto_clamp_overhang": True,
                "max_safe_overhang_deg": 48.0,
            }
        ),
    },
    {
        "id": "zen_martelado",
        "title_pt": "Cerâmica Zen Martelada",
        "title_en": "Hammered Zen Ceramic",
        "category": "organic",
        "description_pt": "Vaso wabi-sabi de parede espessa com relevo martelado suave ideal para PLA fosco.",
        "description_en": "Thick-walled wabi-sabi vessel with soft hammered dimples tailored for matte filaments.",
        "params": _make_preset_params(
            {
                "name": "Cerâmica Zen Martelada",
                "height_mm": 138.0,
                "base_diameter_mm": 82.0,
                "belly_diameter_mm": 122.0,
                "belly_height_ratio": 0.36,
                "waist_diameter_mm": 92.0,
                "waist_height_ratio": 0.75,
                "neck_diameter_mm": 76.0,
                "lip_flare_mm": 1.5,
                "lip_bevel_mm": 1.5,
                "bottom_fade_mm": 10.0,
                "top_fade_mm": 8.0,
                "textures": {
                    "cellular": {
                        "enabled": True,
                        "depth_mm": 2.0,
                        "scale_angular": 12,
                        "scale_vertical_mm": 16.0,
                        "ridge_mode": False,
                        "octaves": 2,
                        "seed": 77,
                    },
                    "waves": {
                        "enabled": True,
                        "depth_mm": 0.9,
                        "vertical_wavelength_mm": 38.0,
                        "angular_lobes": 3,
                        "interference_mix": 0.70,
                        "wave_skew": 0.0,
                        "phase_deg": 30.0,
                    },
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 4.0,
                "bottom_thickness_mm": 4.4,
            }
        ),
    },
    {
        "id": "lanterna_plissada",
        "title_pt": "Lanterna Plissada",
        "title_en": "Pleated Paper Lantern",
        "category": "architectural",
        "description_pt": "Pregas sanfonadas agudas com anéis horizontais sutis inspiradas em lanternas chochin.",
        "description_en": "Sharp accordion pleats crossed by subtle horizontal rings inspired by chochin lanterns.",
        "params": _make_preset_params(
            {
                "name": "Lanterna Plissada",
                "height_mm": 155.0,
                "base_diameter_mm": 78.0,
                "belly_diameter_mm": 124.0,
                "belly_height_ratio": 0.48,
                "waist_diameter_mm": 102.0,
                "waist_height_ratio": 0.80,
                "neck_diameter_mm": 78.0,
                "lip_flare_mm": 2.0,
                "bottom_fade_mm": 9.0,
                "top_fade_mm": 7.0,
                "textures": {
                    "ribbed": {
                        "enabled": True,
                        "depth_mm": 3.2,
                        "count": 48,
                        "duty_cycle": 0.86,
                        "sharpness": 0.88,
                        "twist_deg": 18.0,
                        "phase_deg": 0.0,
                    },
                    "waves": {
                        "enabled": True,
                        "depth_mm": 1.1,
                        "vertical_wavelength_mm": 18.0,
                        "angular_lobes": 0,
                        "interference_mix": 0.0,
                        "wave_skew": 0.0,
                        "phase_deg": 0.0,
                    },
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 1.8,
                "bottom_thickness_mm": 2.8,
                "auto_clamp_overhang": True,
                "max_safe_overhang_deg": 48.0,
            }
        ),
    },
    {
        "id": "anfora_mediterranea",
        "title_pt": "Ânfora Mediterrânea",
        "title_en": "Mediterranean Amphora",
        "category": "classic",
        "description_pt": "Proporções greco-romanas esbeltas com pedestal suave, ombros largos e estrias finas.",
        "description_en": "Classical Greco-Roman proportions with a tapered foot, broad shoulder, and fine lathe ribs.",
        "params": _make_preset_params(
            {
                "name": "Ânfora Mediterrânea",
                "height_mm": 195.0,
                "base_diameter_mm": 72.0,
                "belly_diameter_mm": 120.0,
                "belly_height_ratio": 0.46,
                "waist_diameter_mm": 62.0,
                "waist_height_ratio": 0.74,
                "neck_diameter_mm": 60.0,
                "lip_flare_mm": 7.0,
                "use_custom_profile": True,
                "profile_points": [
                    [0.0, 36.0],
                    [0.12, 33.0],
                    [0.46, 60.0],
                    [0.74, 31.0],
                    [0.90, 30.0],
                    [0.96, 36.5],
                    [1.0, 40.0],
                ],
                "bottom_fade_mm": 28.0,
                "top_fade_mm": 24.0,
                "textures": {
                    "ribbed": {
                        "enabled": True,
                        "depth_mm": 1.2,
                        "count": 60,
                        "duty_cycle": 0.50,
                        "sharpness": 0.20,
                        "twist_deg": 0.0,
                        "phase_deg": 0.0,
                    }
                },
                "print_mode": "shelled_hollow",
                "stl_always_open_hollow": True,
                "wall_thickness_mm": 3.0,
                "bottom_thickness_mm": 3.8,
                "spiral_line_width_mm": 0.65,
                "spiral_bottom_layers": 5,
            }
        ),
    },
]


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", value.strip().lower()).strip("_")
    return slug[:32] or "preset"


def _user_presets_path(storage_dir: str | Path) -> Path:
    return Path(storage_dir) / _USER_PRESETS_FILENAME


def _sanitize_user_preset_entry(entry: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(entry, dict):
        return None
    raw_params = entry.get("params")
    if not isinstance(raw_params, dict):
        return None
    name = str(entry.get("name") or entry.get("title_pt") or raw_params.get("name") or "Meu Vaso").strip()[:80]
    if not name:
        name = "Meu Vaso"
    preset_id = str(entry.get("id") or "").strip() or f"user_{_slugify(name)}_{uuid.uuid4().hex[:6]}"
    norm_params = normalize_params(raw_params)
    norm_params["name"] = name
    now_iso = _dt.datetime.now(_dt.timezone.utc).isoformat()
    return {
        "id": preset_id,
        "name": name,
        "title_pt": str(entry.get("title_pt") or name),
        "title_en": str(entry.get("title_en") or name),
        "category": "user",
        "description_pt": str(entry.get("description_pt") or "Preset salvo pelo usuário"),
        "description_en": str(entry.get("description_en") or "User-saved custom preset"),
        "created_at": str(entry.get("created_at") or now_iso),
        "updated_at": str(entry.get("updated_at") or now_iso),
        "params": norm_params,
    }


def _write_user_presets_file(storage_dir: str | Path, presets: list[dict[str, Any]]) -> None:
    folder = Path(storage_dir)
    if not folder.exists():
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / _USER_PRESETS_FILENAME
    payload = {"version": "1.0", "presets": presets}
    with open(target, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2, ensure_ascii=False)


def load_user_presets(storage_dir: str | Path) -> list[dict[str, Any]]:
    """Load and validate user-saved presets from storage_dir/user_presets.json."""
    target = _user_presets_path(storage_dir)
    if not target.is_file():
        return []
    try:
        with open(target, "r", encoding="utf-8") as fh:
            raw = json.load(fh)
    except (OSError, json.JSONDecodeError, TypeError, ValueError):
        return []

    raw_list = raw.get("presets") if isinstance(raw, dict) else raw
    if not isinstance(raw_list, list):
        return []

    cleaned: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for item in raw_list:
        sanitized = _sanitize_user_preset_entry(item)
        if sanitized is not None and sanitized["id"] not in seen_ids:
            seen_ids.add(sanitized["id"])
            cleaned.append(sanitized)
    return cleaned


def save_user_preset(
    storage_dir: str | Path,
    name: str,
    params: dict[str, Any],
    preset_id: str | None = None,
) -> list[dict[str, Any]]:
    """Save or update a user preset in storage_dir and return the updated list."""
    existing = load_user_presets(storage_dir)
    clean_name = str(name or "").strip()[:80]
    if not clean_name:
        clean_name = str((params or {}).get("name") or "Meu Vaso").strip()[:80] or "Meu Vaso"

    norm_params = normalize_params(params if isinstance(params, dict) else {})
    norm_params["name"] = clean_name
    now_iso = _dt.datetime.now(_dt.timezone.utc).isoformat()

    target_id = str(preset_id).strip() if preset_id else ""
    updated = False
    if target_id:
        for idx, item in enumerate(existing):
            if item.get("id") == target_id:
                existing[idx] = {
                    **item,
                    "id": target_id,
                    "name": clean_name,
                    "title_pt": clean_name,
                    "title_en": clean_name,
                    "updated_at": now_iso,
                    "params": norm_params,
                }
                updated = True
                break

    if not updated:
        if not target_id:
            target_id = f"user_{_slugify(clean_name)}_{uuid.uuid4().hex[:8]}"
        existing.append(
            {
                "id": target_id,
                "name": clean_name,
                "title_pt": clean_name,
                "title_en": clean_name,
                "category": "user",
                "description_pt": "Preset salvo pelo usuário",
                "description_en": "User-saved custom preset",
                "created_at": now_iso,
                "updated_at": now_iso,
                "params": norm_params,
            }
        )

    _write_user_presets_file(storage_dir, existing)
    return existing


def delete_user_preset(storage_dir: str | Path, preset_id: str) -> list[dict[str, Any]]:
    """Delete a user preset by preset_id and return the remaining presets list."""
    target_id = str(preset_id or "").strip()
    existing = load_user_presets(storage_dir)
    remaining = [item for item in existing if item.get("id") != target_id]
    if len(remaining) != len(existing) or _user_presets_path(storage_dir).is_file():
        _write_user_presets_file(storage_dir, remaining)
    return remaining


def generate_random_printable_params(
    seed: int | None = None,
    current_params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Generate a cohesive, aesthetically balanced, FDM-printable random vase parameter dict."""
    actual_seed = int(seed) if seed is not None else random.SystemRandom().randint(1, 99999)
    rng = random.Random(actual_seed)

    base_state = normalize_params(current_params) if isinstance(current_params, dict) else copy.deepcopy(DEFAULT_PARAMS)
    params = copy.deepcopy(DEFAULT_PARAMS)
    params["print_mode"] = "shelled_hollow"
    params["stl_always_open_hollow"] = True

    rand_wall_mm = round(rng.uniform(1.8, 4.0), 1)
    rand_bottom_mm = round(max(2.6, rand_wall_mm + rng.uniform(0.6, 1.2)), 1)
    params["wall_thickness_mm"] = rand_wall_mm
    params["bottom_thickness_mm"] = rand_bottom_mm

    # Preserve print mode, slicer settings, and drainage/saucer preferences if current_params was supplied
    if isinstance(current_params, dict):
        for keep_key in (
            "print_mode",
            "stl_always_open_hollow",
            "auto_configure_slicer",
            "spiral_line_width_mm",
            "spiral_bottom_layers",
            "spiral_smooth",
            "wall_thickness_mm",
            "bottom_thickness_mm",
            "drainage",
            "saucer",
            "resolution_angular",
            "resolution_vertical",
        ):
            params[keep_key] = copy.deepcopy(base_state[keep_key])

    params["use_custom_profile"] = False
    height_mm = round(rng.uniform(115.0, 215.0), 1)
    min_stable_base = max(64.0, round(0.40 * height_mm, 1))
    base_diam = round(rng.uniform(min_stable_base, min(126.0, min_stable_base + 38.0)), 1)
    base_r = 0.5 * base_diam

    belly_ratio = round(rng.uniform(0.26, 0.48), 2)
    waist_ratio = round(rng.uniform(belly_ratio + 0.22, 0.82), 2)

    # Bound radial slope dR/dz <= tan(30 deg) (~0.577) so base curve + texture stays well below 45 deg overhang
    max_slope = 0.52
    dz_belly = belly_ratio * height_mm
    max_delta_belly = min(28.0, dz_belly * max_slope)
    belly_r = max(28.0, min(88.0, base_r + rng.uniform(-0.35 * max_delta_belly, max_delta_belly)))

    dz_waist = (waist_ratio - belly_ratio) * height_mm
    max_delta_waist = min(26.0, dz_waist * max_slope)
    waist_r = max(24.0, min(82.0, belly_r + rng.uniform(-max_delta_waist, 0.40 * max_delta_waist)))

    dz_neck = (0.92 - waist_ratio) * height_mm
    max_delta_neck = min(18.0, dz_neck * max_slope)
    neck_r = max(24.0, min(84.0, waist_r + rng.uniform(-0.45 * max_delta_neck, max_delta_neck)))

    dz_lip = 0.08 * height_mm
    max_lip_flare = min(7.0, dz_lip * 0.46)
    lip_flare = round(rng.uniform(-1.5, max_lip_flare), 1)

    params["height_mm"] = height_mm
    params["base_diameter_mm"] = round(base_r * 2.0, 1)
    params["belly_diameter_mm"] = round(belly_r * 2.0, 1)
    params["belly_height_ratio"] = belly_ratio
    params["waist_diameter_mm"] = round(waist_r * 2.0, 1)
    params["waist_height_ratio"] = waist_ratio
    params["neck_diameter_mm"] = round(neck_r * 2.0, 1)
    params["lip_flare_mm"] = lip_flare
    params["lip_bevel_mm"] = round(rng.uniform(0.6, 1.8), 1)

    # Sync profile_points with the generated 5-knot silhouette for seamless switching to custom curve editor
    params["profile_points"] = [
        [0.0, round(base_r, 2)],
        [belly_ratio, round(belly_r, 2)],
        [waist_ratio, round(waist_r, 2)],
        [0.92, round(neck_r, 2)],
        [1.0, round(max(12.0, neck_r + lip_flare), 2)],
    ]

    poly_choices = [0, 0, 0, 0, 5, 6, 7, 8, 9, 10, 12]
    poly_sides = rng.choice(poly_choices)
    params["polygon_sides"] = poly_sides
    params["polygon_roundness"] = round(rng.uniform(0.18, 0.72), 2)
    params["bottom_fade_mm"] = round(rng.uniform(8.0, 16.0), 1)
    params["top_fade_mm"] = round(rng.uniform(6.0, 13.0), 1)
    params["global_twist_deg"] = round(rng.choice([-1, 1]) * rng.choice([0.0, 30.0, 60.0, 90.0, 135.0, 180.0, 240.0]), 1)
    params["auto_clamp_overhang"] = True
    params["max_safe_overhang_deg"] = 46.0

    for t_cfg in params["textures"].values():
        t_cfg["enabled"] = False

    archetypes = [
        ("Ondas Harmônicas", ["waves"]),
        ("Coluna Canelada", ["ribbed"]),
        ("Cristal Origami", ["origami"]),
        ("Coral Orgânico", ["cellular"]),
        ("Trama Ondas & Frisos", ["waves", "ribbed"]),
        ("Cerâmica Texturizada", ["cellular", "waves"]),
    ]
    archetype_label, active_layers = rng.choice(archetypes)
    depth_scale = 0.72 if len(active_layers) > 1 else 1.0

    if "ribbed" in active_layers:
        rib = params["textures"]["ribbed"]
        rib["enabled"] = True
        rib["depth_mm"] = round(rng.uniform(1.5, 3.2) * depth_scale, 2)
        rib["count"] = rng.choice([14, 18, 24, 30, 36, 42, 48, 56])
        rib["duty_cycle"] = round(rng.uniform(0.38, 0.78), 2)
        rib["sharpness"] = round(rng.uniform(0.15, 0.75), 2)
        rib["twist_deg"] = round(rng.choice([-180.0, -90.0, -45.0, 0.0, 0.0, 45.0, 90.0, 180.0]), 1)
        rib["phase_deg"] = round(rng.uniform(0.0, 180.0), 1)

    if "waves" in active_layers:
        wav = params["textures"]["waves"]
        wav["enabled"] = True
        wav["depth_mm"] = round(rng.uniform(1.6, 3.3) * depth_scale, 2)
        wav["vertical_wavelength_mm"] = round(rng.uniform(18.0, 44.0), 1)
        wav["angular_lobes"] = rng.choice([0, 3, 4, 5, 6, 7, 8, 10])
        wav["interference_mix"] = round(rng.uniform(0.0, 0.75), 2)
        wav["wave_skew"] = round(rng.uniform(-0.35, 0.35), 2)
        wav["phase_deg"] = round(rng.uniform(0.0, 360.0), 1)

    if "origami" in active_layers:
        ori = params["textures"]["origami"]
        ori["enabled"] = True
        ori["depth_mm"] = round(rng.uniform(2.0, 3.4) * depth_scale, 2)
        ori["cells_around"] = poly_sides if poly_sides >= 5 else rng.choice([8, 10, 12, 14, 16])
        ori["cells_vertical"] = rng.randint(5, 11)
        ori["crease_sharpness"] = round(rng.uniform(0.55, 0.90), 2)
        ori["stagger"] = rng.choice([0.0, 0.5, 0.5, 0.5])

    if "cellular" in active_layers:
        cel = params["textures"]["cellular"]
        cel["enabled"] = True
        cel["depth_mm"] = round(rng.uniform(1.6, 2.9) * depth_scale, 2)
        cel["scale_angular"] = rng.randint(6, 15)
        cel["scale_vertical_mm"] = round(rng.uniform(15.0, 30.0), 1)
        cel["ridge_mode"] = rng.choice([True, False])
        cel["octaves"] = rng.choice([2, 3])
        cel["seed"] = rng.randint(1, 99999)

    params["name"] = f"{archetype_label} #{actual_seed % 10000:04d}"
    return normalize_params(params)

# ===========================================================================
# MODULE: vase_studio.studio_ui
# ===========================================================================

"""Self-contained offline HTML5 + CSS3 + WebGL2 + 2D Curve Studio UI for Orca Vase Studio.

Generates the interactive 3D & 2D parametric vase design studio for both:
- `mode="page"`: Wide 3-column studio tab inside OrcaSlicer (`PagesPluginCapabilityBase`)
- `mode="dock"`: Compact tabbed side-docked panel beside OrcaSlicer's 3D Plater (`UiDockPanel`)

Zero external CDN scripts, stylesheets, or web fonts are referenced so WebView2 runs 100% offline
without network permission prompts.
"""

pass  # [bundled] hoisted __future__ import

import copy
import json
from typing import Any
from html import escape as _escape_language_label
pass  # [bundled] resolved intra-package import
pass  # [bundled] resolved intra-package import
pass  # [bundled] resolved intra-package import
pass  # [bundled] resolved intra-package import

if "DEFAULT_PARAMS" not in globals():
    try:
        pass  # [bundled] resolved intra-package import
    except Exception:
        DEFAULT_PARAMS = None  # type: ignore[assignment]

if "BUILTIN_PRESETS" not in globals():
    try:
        pass  # [bundled] resolved intra-package import
    except Exception:
        BUILTIN_PRESETS = None  # type: ignore[assignment]

__all__ = ["get_studio_html"]


def _studio_ui_safe_json(payload: dict[str, Any]) -> str:
    """Serialize payload into script-safe JSON (escaping `</` and line separators)."""
    raw = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("</", "<\\/")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


_STUDIO_UI_HTML_TEMPLATE = __import__('zlib').decompress(__import__('base64').b85decode('c-ri}YjYz>k|6fIe?>HAryHmOKs-nmi&bPFi)2;TOjWUtWOq+Dhs#L-2_l<7CMGjM66`72+I={a%uWxxlWEt^WVUxJ$z*4y4{JK<)@)@unQi}*`33tE<nHmvh{(tUz^dw=ldflq0OH{u;o;%o9^v8f^wWc*{nKyX9<ot78Sj4b6hGM53omyn7Z)$zygYrm_v+%+-kTQ}7Zo-LVm<lb<?-SE>C2-xl;@>hBOUn@UoUd{<>Bi?$VSM%H-L|cpL(o6^5Vo#cPg`V*x0JDHJK55SpPckZ>CY4R#-m@Q$K`)H^Cqs?F{_upzk;6N1X*>kOtnkk@UT>zte8EIG{90$Nuh7-1pemUgEQpbT$a0r)xa@lcz~K$ItCJiqiTgXL`d2UVK$KXFq(xSfkOqY<Sb@Hv2_;v%S^sKaq)3FZ9Ql>~~t7O_kjD;sK;~Hac6~mXX>RMc00edHrsy>#4jToX%1N^r-!~?W<(j`$ife_D;9+NCT*HdlA*`wAb5PDt9!4HpG`bui9C!v(BSB>vrp`)!f>wi84_<@Z&}@>j5#Kez)D-TyL3qX&i-@khk7m-`WrzO#R!mG4X;B(tUr}85-%c)W^O*_PlPdqh$<&2_$d&j~;D3;>i&VOT+8;VNfBb)$+C;Z{~6o!CI}}(A&u8C($q!{cP14P!IlWZeT~-8?}6K-Z6KD^(|2$NxgKIG@>iQ+uz#g8tFG)jC~&td)-#c$mz#HN;w-a_9AEG4Wb*-%of|4-m=a*{E-b1|8I6>Yh!N^0H_4WwK=^t(k4LJ$5z@HhNs<;iNgp<;)TgJyY}L$=sTv?S>?pPjC}Uh%SxRgJCFTFGEY)}QfJS`L3s7r>z~l?=T!VS0=A0k?5o}^OlNh5P#cLK2g90%YZ8UgHmmG=F!Kh1$M&Ov5AgS+Fp0)qf>@uwhBA#~|8h3=V#vcP$<*ruo4@<SoOI*ha+Kz0oz7+2tQ*pQ_N*Ij3?B_W_pI|hAI2s(>nuRltQ!pcb-!OU>-vud?Lpr)>o$O?vOlfn<5t1M8*B{v{<?eO^|t!m{xCoB+Wk(a({oI`jg8ILqgHO>J?d?3I;Iyf_}1e`y|Rh-=<#N6;l%5LfN6I~!n8ZfOgyc^`i5iTwR?~K^`2|u4IXcG+!Jr`xZCP%EHUxgG%R(tPIIq~BLlqnfEceA-8PcoE<pN=;eaFrI`QI5q(0%EdV>L#X;EEVE$dKzFef0iF2T%fwSI|(M?P|P_8VzC97i|XY!m>0g_zd!`d626Gz$lE^708lwCP9VD3<Ap5h#o1;n14|<GC!L#6VU6dgP;|Xl`&>0W;ojsAe^Z{bmWWo<H{ckQPQEUx;q}-c^tam=jnjN7QXE#1%JyWpzLV*xr^UlYShH$2~9BDIsK;#7IBixhgf%7zn{fLZb+zh9EU!;HAQfquHdFt0+jR&nu#eNa11><m%&+79rqmnh*uxHBRTO)SIPg6ry4RA_jyf5tS+%!xe-hkf^CON?NKIca;L5n+a(#z~KIPOdtnAG97yWZaDUd%J>NrKL(sZ1PlvMW)otvQoaP>YY*6$pq)WSpTYP&SX0<WJk^N~*x)j31h8}fA&~}tjLF~6k~A338$xs2W+e3+JwLtiIm=&qQ^d_#LrthhFiYi<=A0C?0O*4VqBxB}%(bB=tUJNL8g-JiHAR_Z6vKKa=J6dY0|Wndn|1g^ZuWrF1`R|yU8%d&8L>Q1g0LY--I8dbdGJ4PmPR_Bada8!^Q2=<6#3g?*GGBs;EV=ly~HBWsA{{rG4L<zQgvdjU)H5Gr|~9w+<PpuEWx7MDw-!U$y5@^D2riiNglhDu&$8Bf;^<DC#!O~N&XBP+7yjAx><c(g}gGFl}+axF<6iIvZM>#t`fL@nj$a49N^1FQ?U5W2vAbGk5cz0_NE-wHON-pWRfC9l1=C_+I(1MB3S&yiz(f+W=zN~AFte6q9sWRY;p>eELTzjZ3?=OU=R2Ribhdw(%=)MgiVO;Vbq^-o`_~CvVFE%=@1Hqb8`x;iGwi>YzZ2Kv@kBs5*n3IxoEeYv-R=g5^07S>WYKsATO$axz)a1!eOY++{#%36Q&A^<Mg)9Ha4$sYQ-|FrDPa1V-_daj%gG~%9M|0U88_Zu?Jfp8-2|!A6P-8S}B#ePFt=|*)8xuxLot8PJJ6j@kD4NV=wi;tpbf5TtzVN%~~7oRV1%9=Fs9SA+&Z~ZLm9=V#Rf7p+t);15}J)ngmG+8?7||a}7?WexJ|f{Hjraa3S|QlwmYFbJL^MRASw1(>&}KG-<`rELk><dFs~6bDhoEXSK{MX^efeblQ2Ts`wU{*R6#4AWpH@PSd-95~TvwsMEwcAP|cnX|pJfz<Tqm-OUy#Di(7LqEuIl9+_IvBd3_%;7V<&dalvU9$iGw)!c?hDn+uoo*>521-h4p_YnvsETm&p%g_ccLoFwLT#Nh)8bj&gwa7rV1ca0O7p*78+OdwSiM7IDn$GR5t)xW5!V%#s%yt;1)omCUuQvukQmkoNtB7k+vMo)4hp!_pMCHp0RhAXF&Vw3cI!6t1y`z&2U^l!mh;3n!W7S3gd_&a?26?2^St!CMMy}IE_C#I=NYes0k}}i6B#vRf=Z%JUdQ+Agl%?Az28>$iX#6q_mZZYnq{UkRRIK)7HLYc#pf3{GM!U-8v@E&`*PB3GBZr#?uVJ#YZ=(2$W*K`CgCNm%4{lV>51BPARU9eQ%?0)nK#-7wPY@`RDb9-qxA8!hb-QRqLUmAVs@-)`UE4z#<?iNsk#>Wl2mtv0!F_B>qooVBCS2$VJFe5ZN*jySet`fMwW+jTT`l_yYV+!RQ)}TU$i_E-G*a7F0z|GZD-ciH=;8cw5cRLv>uBJ!H{Nw{>0t$S>h%&<<>Z3Z5!Zen&|dm%0wrt2Py?vgNU@+Xe#-v)!23mpbtf!7>dboaLNA-xkSo4MX$22pNf`H9r7d|{xK+BcvFKFi9Sbu8B9%qgNc80zmLk3;6YuIo(agFMwV_PkumCnSEA3B6G8Z+me0Kt7$3FBjVV|)RU+AHlC`AgCD<~guCulOLeUPcYCG`!iK!K9|F?NzS4J_6kovm!THtvW4HGOP0o%%35iSORP+mL!|F%#c!labor^9Gms_P2^>X*NoktXg^_$~j5y&G}Xb7Bc+X*iZa4$@GRPB{YV?7-?R(WlL;_`usMNy91eYMoJ0*{ZTMAwcxJQg6%DVjbZ{95%c{_sBHJPOj74W@H?Y(OH07oa=WBXJx`2E(m<We9FPUtTI^4KFRga!Qe$gzZLMbSrs6i0I{IjBn3|kJ8<E;mC)>y&#!*so8p-u2_MuHcqm`%SBg?|x%vk5+8`zodvf^&*dTzIMJ+T*V)E&hJj-p!WIp@7iU=4x6stZ<O4bL(XOJjiSFj(v$bz9~ZQg_p>!F_-;F|8To%JxI?iJ(zfZQd@cmX(~cxVKJM+VRy|23%@4>~V9eaP?DC>jO7q;E$D3olR^o20+fFG_lELr^_2AM1%Mx&z-ED#I}1TubZOXWnN@nK3g6B59ZirUXW`pDn&ZCW7{`B**^eVT68R(>UOhT>p|jO`wan8`g`O|GJTh_pvh90)99I25hbDQ9C*pdFENg-wlt%uAG(wVt7vw#YT3j3WWDF9Yti}C3P-Q&ZZ$<{v0QmN@h>Mx$^kd1Pi}&=KjJ2Xe_7_p@Ut8ycQhkft=iboGHZFm)@XAlzV^iZ$?f4n%UASmH4V+Z%howy`?DB;?0ez0m#}BiEsb*@6C3^@NTZn4;S$y7<Etzg2RXOke!*MY=Up%uvo{8dxx`JW(`lI}1^qZml93niA&6%EkvO`M{6W?f;ls87lDwRHZ`;$DtXr%2Eh*u)z-h^4pcJ!l*5`f%uo^L#+tJM7eYW^~)P-v$JFuV`3;Z*9wNVhJdHYwo&E)$(2qwy)JOO&b(zXvZ<7mt`Q2J>+USLWV?_hM5ZH`c2;6CmK1|k`IJ+Vz~ivI3my~_|<8?BZG_1YU}B4Q;w$Rt5Ho9OEGMj7LOfHh^^GQx28UwRN}77giqD?0+T7wqG_%liEO&PN1k76xh2-cAu`8+u7wZmAJ%&(ir6<{hj-mwx5ENk|hu1%A+cc)cl@;ZUfrHQJR{AbvMib#BTz-R4N<*w$FkA<aRTeruNAeY@GUOoHx*@Gg*?-cg*cc}SZ6kZpbzkh>GIZrJ^ovDYhe?Pw?Wrk-X9XuF?unX2067iqXyJ&i6e$EJ!&UsrajTv8yaedCl6H#oLsHg<$_g{@I^*R8SMDmurpP-b>QcK)uxZRtRb`k6bs+hPquFhh#%jOF~+SM;6ON^&jS-tPG@>~g<Wj7p{Qq_E*~_Sh6%m;SE9RB8L9=yaByR@y`<WOlO)`XFuhM}Gebtf7Z2KL(3k_g4XF5Y6Ss@tbOUQ~C$u^Z{W$gW`MrJ`e$qJYRWpR8#1@2d5K=`voUFwi5Y)>@(+<%wpGE+1{ofW*#a_pRLi%_HRGNfsk>VU@7-o*A9EGduDT&-ju{zbRKn2)$38QEt>PlmiT~YuVdl-vy_&RsgH%TE;s78z>Wh+7ae2X&F``1<%gx!U8&rTks7-#K6bW0+p=a;xkfL1po%(^Z=T#gq7zygAJ#o!UyJ*IG=0_OK)|)i@x!uL85X#q;FJdSUb#f|gSZdNwU?rlW!;W)fU<5m>b_Cd6-UiK%5BYGj&)Oh!M(S<rSCG@ZJp<xhDCSC)=Tw(VR(bCr%-epOi==54O_hUuH1AXC>s7X&^pN)uWl4=NN)KCcZ5zyLH{cBlZ5@#8GKV`o}aO|ejH4E<fkvu<V8lhff{m)@_whE$}d>X7C!R`usRNP?|H6oS;kg3Gq&v2`zJgCU2*TC^HKd-6djjzW?ABxY?%W$9rH)<dMUUdvC5W@vw5W_&C8k1d`93*DcTrXUvjf*2~PSL`#NstgM#_A%5W}u@K8En7GW1UY&;)Fu$qOJ+46V9_gA?Z3o<y3BDy@Q+#O2}?Bx0`d>Kofj7)jA%q^Pi<_oL~{VED{)?l5D4r%6^yl#tqGHCtf*h`XPC44j+s0llWqp5II!Np+~SGNS<59))ZZyAUay6lE~O*LG*X<XX!g|g~HpZjdMFA=uO9Bv#cIdwAc&Z9y9_y-&%H2eT3N%y%hCj6ZwZ9d$Zl)?NdJd7l+#%=7)SH1REwtK6?E$YZp_os)$tzoOh+THtHa&X;)Mq%f^2rYKqn#nYXL8(U<=tj>AL%-mhy+poBh0c_(g@SQY$S>!eBF6<fH)~rFCc37m?L4tv*t;c**b)~vi}dk#E((I7mIOWF9(wP~zi!YNrNnm7Z@4@{uwc#URk98o&|L>sSXY5#idOH^1~|P{Itabf;h@*Em80)X)ZwU`m!#YL#^zGXwQh^J*4X|mT@s;NKadwEitw-M(<cEHwH0Zclyc0UhC_w>R)W@v%!jH_A^i#bD_Se9{Dr<`#U`57<7F1be69C(+mHYYPIHS%u=4F^=}HY0^LoKJNayU!uMVU>4oZu5d1wh`+?rnU@_5%aW*%#C4^}-@-z=DM*jT<_`r!|j7W3deZv!mjmw_D<;$H=yF#Pr(m7cLKx(V=zANAX4n$eYeK>(ej(}F)+JaE@mq4#2RRdWJfu-3F6Jr-w~omL@iu?{+*qw`@2^vv(F(^=$qDT%+b>w0?_<3HW1%#I}y;>1tmpud_^$veGj<7x%pTIuAX*S}ufwWr;@PxKbqWgIc!*yR46G^VHj<4%#IzmAb6d$B{1v6yX^di5^g)poa*(@s0qnr-WFWlM_Df#sQ61h8DBM(Paid+EfRLfK0{9JtMdB|_Rbq|7oNy7!G)^UiL#TRT_oySz{%x$&egfLNOzn<vqaojlO7Rw~m`fG&FbgN8Tu@%-a{=GI0>S69UWxBGawu^|jeQxolQ7FLJpOSs%{4r+HZ_mRh~T0wlS1u?7Co{VX(Qh=jPX|5WmL<Gld9p7*nWb*D#VLS$l@b7J<2{}!Ghe4Xxdpp|U@UoY?+|fNZH)_SAMK5SBvi7JfqnE50Cc~ycf!DvgwcU<VERRWf+#{jRo<|X$SD|jn&+cHYp_Ct7*F`_5H|(nG&7;zgEU*T}k?ZKv=!BYxMrgO<AzEfXclFSHW_%6T?vib~<)-g?(QZ?x_OY&==yTEJRK9601A*lNx4g>+s5oGS+IS~(1&>#&?Plvy&8+@D(N{Qxq7W<_8#>)?JQ<|ZzvU<BP(NqFET?fQacQ~+kNhznZ9`WamxC7@Axmyj6lguRy_*jzljD8Pc=)fC>%fQDE3<XCmgcPJB`JFo0b2%r9$|u9tT0($+Ow5>7~J{;W8-OawUu1wA-t=={U!{D!6L5#!|A2Hx%ez&GN|1@reMLwMPc}+#UURTollulU(f_iH*4y55<`=C{P?l8SN*tkeIp$8vVk;I1x4`o3d7Z^<$?Nf92JKj%<132b2}gKKS0a&k6yps+dpL|FAokI2S@wAX0MM94q5egv>A+>R67+6Gg0{+gO-L~jKW6x?<DN$4ttEz{%Q#8L$(cP5_(9T+3m0*$khu=*@09o1sh{17u0mcMU{)Ua*Hpj><mb>g56%+D%<r-%)Cb1xWTl(QFQHi#n?1uO|f_T)ZN#PBUs!cZU0zY@hAeU+y2EPyWD}*yRzo%XAvva(~lG!p?f58bCG-&LUr$(YqwDH+cza6R1n2TvY%j`Rw)b_OR8R4!j2b}EjY#TpB5nHART&tehTxBUXG(4Fhp6&QbLu~S3a3;06axfd#3_R($vqBX36FhLHh-{Xo=t$D+x0jqJZ(iTA0D(ZA^mkD4OBcb^V?Y;3sZ&1X1{5+LezfqHheYNWPT&*C+b)c%No!@Z=Z=A(sX9`+~THKR!y(_hb}k$cO5t1jZZahu8i%ny$bhdTrU?g5Ld;iI303RCRrh6cj3-56tb@czcHhoy&NkMb+7AWx)bFn_95Ime`?qC-k?YDYCXVX45$O9v!KY*_7PdK-rrotOu02Vd=<ch#3d5FK(DNMc5*$)eyCQ&{z4^6Y+jX>xo=HaHqNj5?6CR6;`wEJkf4$yvu=R-Vc&8#tx<q8do{4vD$`UohR_`zv#8Vh}fvro@8qn9q8$5{(4I^bKv)*n5?O78WGL@;J^7Y({eSLoAE!`aG<UqV;`J#=)z?~==VR!8-$r<3br>MJ?~>jpNQ;6G#sL5H|jg44FxIhK6$z(UjBNzCf*_=Z-0%|vv<o--&U`h*|HyM4uWgeM{hw$(;nu4EXJOG+Gw!TqqpqK!@YyUW7cR;s(4Goti=<l8Who>YVT2qTvtB6BT-?bPVZFg7td5ZsF_?}a(!^8(%!5H#gu<X74}(lyHjbQbJ9Bezk>TK<DCkQY=xm$*cE`+DK1kR0%oV#QAs!weQ&x`A@(qmzXvN=re}?V=1skH#0EQ+*ITSR+8Q^2`Pq7Nqu+r~{MUtl8{+%p=0>CW2){Nu%`RJSK+&YJ-t1zn#ztek-)J}1S*yXzK=D@q^{%q!#<&R}@x6vV`~wJE>=7owXS>Z>dL>|=>q|8hYcLkY<H8@X&<7w_M7~O45(30p=m1r5JZFbRjk??}3ZPT)t)c9tiiBrbP{22IUliwM1=ruPA70{MZnc0ZyzvZKDjawTJBly8Fz9<pg?Vw{ai@lz%7LGN>|$>She0TvHpUPBKn}H07y7a(JX<x`D#E#Ze;oXNh5<rjk0n9akE1ZS1LZ%MpiYs1bYXbo#$$tsA<<68L0`?V9F4WW<CR^Tro5!x*ajz<qm4W#Kb|=V#<1jbc3=2lJ_UWeX!MrnI)>W~nj-7FVe_orfA~9$sPW@p@;@6bHkmL;Yc<y=lN<$>qX>q1FThDT#5Mf-5b#?(gD(E@pZ{Mb@TY5h^o1zoY?Bj<W~BCti?ML?6$DJA8ie+n42rGT=qo6}s{3g?e)wGtU$*2Mz0j`zV74R=JoXm>KlT;yZ%yETw-7kY`Dg-*aSj9SsM&11`;UM9-~8|HL86r_Xm5oC;UbyEFfa*F{sh1IKFsXK#4j5ISI=R2UDS0f0zLiv95CUej==DNQQ@?%gTuvQj!-g1u}zzzQojMK-IPJE0MN|4^c8-UuzNwzmVUMO;_%|=ExuBEa&ZCOC8R|iBtOgY4jy>%6<cGk$Q5(<kAL+aos5fLIIj{DlS+_n<elz4JCSNZ=qct_`vYblxxiOpVWqMlnr_vl-3os2A>U-p6c?Q-Ao)V5GtZ-V;#u7&hOUEEc8(2MW$g0X&t7sb_}t2{f%DYemt5li_&-JWgw3tdJanGEE3WG4z@M(caAhO<dhg{M)@|$`z543)8}`l7@vl$b?(HASp~cN~OW#wbiyTD+^Xl;VDdRx4+1um8lf%;!_K=;teD&qgSBIykhwuY~Kz()m^&vYvczJpxl}egb{A^a>$s(Og8_}sgW>LX)k%Em;L0P@=*pKIQOI=}8U~t0d`yUmnpO|N^ggSB=4%jGRt;|_8Ut@%zyV(f6K)(SnEC)UXK^sR&ew}noa&gr^iwEbHwNe;K;UgX})9odG^j66UTL3LuS=ohw^u}O$+43-_9T~*60^4QuwbHGwnmV9f*w8t0vG59&!A-CRz~1cpqi77$Y^U-jn)s+&@!HL1)6o4~^aklU4B|;C!TF(7j^r}7R*u5a6)a@;Agd8!Sl5%Rz{3@Hmqc+rzOW%{`yLoo9%`#vdm-@x({@jzL6o@KTZTY~9C1ZF2VJIvm2mmv-@v!`Lv!gz+{ZA7D9ZsIHJbeR@9_KkAp_<@buouZrtj{1{gFTY@&9-)EcnQ24h1FdzV>IyeVB-EURo?95_hf2x;m>Q?K86G)ZQ%njJ?Dj3)gcM_3w}Z{FR8{Y<u@7mBJd@UF^jSgWi5djrO4RPDz}Z57BteLxooiR6J>SKZyJIaJ0khu_$TwNrk?wl#8Tk91TS*ByH&u;V6w6&HIbnLl?6AE)O%efFBK16xz;4l*hn}?Q#;n3a(?H2wBLRMI&nmhP0_6A|wz8X<->Fa*L?jYGr#wU?(C!^CA|Y98xXbqJ>l+eMf-6iV4Te+x-r`gV0L-@vqpU%_iEcF8<0>UyK>7`PLZd)`q^oZ(0kyYw<}VIZ}cX*dPD-zvPTxz!N!9QYc%pAcz)4Mz$u53A`N{XYR$IX@e+<5;lcSz(<I?Bw}(#Gv=Yg7UhdAY(HUM&kJs&W&ux;G9sv$O?ffPBn9QBG#$)Y$LQh|9Zy~H(7EDZA?g)Jf+jxl-Nj^*lcJ^&_F_+X!VdzE0%;`pWcLSXldDxd5Y`tGQBmWZ75(ve{vI_2IcU>->8dwgkfirQ%4^;WY3TQ_?uBz4OfQBY?ft?*FW`e5l%9X>k4ss{sDi7|Wd!;<{7hD?L%Z1MdFZIO%<BKzPe$xGJ6By`XJsd_Kj|W`q21+;{qcVVgByym*WP&K6)w<aB+P(b;BL(r*NWAu!77smeQ#W(Xytz3#t%(>xu=Ljuz&dG^zc|&-Y@aj-u~%Ju(G=c?3=@9FJ5)n*Dnvhd3$txT4-_WE<l;Btu3)Cicx+U)r;jK80p17(KzQcnl@hH;qPlNMe}zIS{DZ7$l~5+Y^3vo6`sS`OU$<B;A>+d09UlCa<@+3nUW1K*)O8gRC$EpPe7#|4^UmaGBqC1z(po3q&{%eVZwiUv~mA*jRPuy4cI|lj?&c2LDsT%_x<?CznK8Puv3w`3~+#wf=UK0npl<)!l&B|mEE^d-1os!@z^sAGwRWpECIY9;kCkxUL1vYehxU#t?WLdY#7%bXo81HKe`5eXbI>T@E`}25_kXcumAi1jU9U+H-5v`*jo^~1D{n-$s_W|zwZZwsI~+GadRh!L#FS(_NKHggYjWTFv(f<AO6+>*xrxLD{$95e1p!3WOnPZ9gJpNPfL25SI->y#4Jo~oHiO&4p9B8{}x6mg_(?s=@K{;0n1S+dO~OZ7e&maFx-H$vj{wu+5O|c_)96wmw=miGdxdQ09llRcK_G^H+zeEL^z68fDaO8u3H5Pjiua?^MQ?=*S&znIrTxd9KyT|ZfWK$gMS)?d9-5le{Tkc#4$xS1iJn8zt5d<7%M$V>n|g02RkA6Nd8uXik|c`97gOJJ(y*QY?8z|kIHQ6&pTVn@I@8ZX`Lv~i}Ldf7@B|a7scm$W(|I@35}0H3{lQDn;^?D)Qj14jWxTkpQC}+JUM-ZZZxTX39^Ls*VwZN#Nu8LR&38cZORerXqGm>T<-Y;HpWd5;dbhxj(u$`v+V2)`^@Z*|N7q)_dBc2`+N{g{4n|P{{%b9zwLtvnXrgmqxs;Y5|o`ff0~17@fKdh0`3vVqXkFa+KsK8*$L?vvi9yC8ggFDe*8D6NqS2#BB~AiHrFd8tr0QcGsgQ#&kkbv0FB@tYR6JTQ69$n6v^C<T}-H--s%_p9S7yQbvqke2-k<Kr2}u^mz{)LH_0nHUj6<(?j9fgI)B)0s*+a2`Nm#>o}JyxE>pDi+us$tw-}KP%%CWO(G~0R8hef>+2vbl+&z0dZt%JeT-TM|PIDcgb(<aM&WT(3{%~EJfH)pqj3OM(AO8wE6-Oi%7I%zlHmIh%V*qYz<7evDAebbEgs4s?wZ(m+YVO{&+nYcBCI7S8`sq6q2?YaYht%6%|M+ij7k5cjEa1Ma=K4SU?N8qy?!{QyeIATGd@Ko9ue7<ubn*=mXLjblSl?ooKYd?L;{Z?7<KV}?L7TbYsMF|1id702t+jErun#VQh_F$=7MJ!bnq!W3mp?Dtcb^8bsBx2DX>^)L=`UKt!DhdM_HVG8TN$AG1xN*41P^cFBa~vKU}abd^KiJ;?{1Y~4!BCO?_JYs#6I&T(<g?QUS?UL5i%+EaR}M!Z*6pWcmDWa{m<(g&RKX5D)sP)fWWSA{P8dT)y4+{+#N{3pIxR;TyP8Nsa;btxLzghTDwD}*_cYwzK2^7!U=-C1!bXRH$~i6s^oP(r*Q<ucPc>=Rd!z{CALU$-C-PAX8@3V!BcmiqjRo*AFydO%>l)<UC<cs)lPojDhE>}@8Y@Vy}BPbIuB`J;QfB)4dT2nfI|y@MvY(xGcd-4M-`Z1=o*QKtl|Nw>epg_5f~vF24kOn%N~Ly7YBDhYfK)4WFXH{_Fb)nLBz$h1!}P#X|BTXP-dqh&Q}aSFwxxoSxR=KDI0933we9Z+&a<kv^mZ>aaRK@=Q$X+|KmSn`(UGjwJK>*ee1_S4EAl!c_dlXfV-jwxG>+LUHUKoANJf!15c;;cYq!}0z9_yOAt5|55d7imTWNHVd&jBY=UZ$_C}60$oTU)cx_~-(jr%wok|<eLzC2>!dK-R-7=k?)yg~WjUAZeOHxYgareeeysMDE2m%V&aJa~zL|Tr#@v!tvQ^xqqJ1y;Qw0^mGN2E^{`7rN*GrTum>Y8(+7Vgv^zkKm!<|6ma-m6z&vL3xXeDm_n3syZndRv3}d3yMp)31&X*{i*850BA-?(ogmhp(U%e0{NZe85XTWVpqD^yXwq7dme3uI5A6ZrZ{BKZ6+ymJB<Z@>^il!?Azu;p?5Cl!BaP(NKh1*{7q)Piv(<ck(`(^DIa$torTs;vl*o(M=CesHvIKpyk>UZ3fL^ZwY&e3|q0yRpcyk)Q@oI2~FG*EATx%MyL&7hmND0r5#2@@!hYzBx2agW1qw*r-eUZ)cs|gNC-RMcw6j6BFY)tb*$QEuYz#o)mCsPA?(qu=yoHTqMzqSIPs^Qk5tZ;g(v^|D;cOGWZItfenzFpJH)y5rk*em6xD!%*l&V4(iZy+t`S=nxXCOA4q#xuQS-hyT)@|xpjNL7&zTPmd<%hZeI(%R4TO$=3&Ahu7WL49#Vc7l*hl{*+r+J1JjQ|f*=nxy;a<WifUCBPczD4y6I<@iX-4N9t4}lg7y-lYXqILcQwVJ&Ly};skR%|-@CYL}n~s<vVJ^{dnoa1XoQR(b^k?5k7#uHRKmI!w`;+Jz&jhCaIATLo@CKlASMlVa*2DukkMa0PpfS@iLgM4@I`eS3i0Yt<VT`Gf$2@+(z&#PT_Y%MJ_37$fBch9VJMn^4vgN%;L{%~NV|>#sDVJPgC}^X032tl?%Ofuiaesj&KmL0_9Tj1a>w<clvA_dQ*GS2<Fa{pfS2^y<B#P1z-Wc+(>5kogl+d~@hx|9+7I@+Du*U+C@w8s9O@@}<A6?05Adm}zK~M3Kcb9yWZ_NQn@1Fi*UuCzToom$4<(&2GX=`d(7{+cv@D@FqCQjHTm(b0Ex%~l$I~`v{pqMI!<u$opvmTz@(d>hd$ef%XW8hO1etxLbte=1AKRBr|x*NJ{(&0FrCVS!_FT1Nsv<|NWm;3X36B!%O5DobMB7vdAWU3uxyb2}(kyjpQAkilt?r2Q-hS>)vF*QLu60xcLlT+7NwI<%}MdA&8MWc&>e|b+I#!eHKgh?-;XENEzEFNM|j#C*7q}YPZ?hXEgzKr=hiK6vC{@ZImSa6=g)%FIx5m{)7wz(RzlnpBO366svdONJKecW;I@ZK=U{;@YrAhkD##ee9{#wn~Td`sbBM&4nNf^>#qq|hY8Xgn}C4NU6E2QTFnNbys@?NdB4<@={vWx=KV`OIP{c{tgNsFhul@3Y55LI3$5{(~T6-ZuaW+BcDSH1=bE9QZ?Z4&!n@E}7UY3i}`!uXZXFrLmd7Lj5+5rrsq5EUDsFi8a-+$=YqH{7hdwvF{@%<x8cN^6u$kau~(jw^KE@F+~SQOYKJys!CkQ61yiLJ5WUhEuB)Fjn4a#I&kG2N*%(`^fg3}@+ce_%@p7+WZv!p|H7Vw0KzM~c@IV>?6L0+FX+Yd#0g)|-+cu?*a`hu8bLos7uk!xKOVa=7zK9s=@;9_UrXb_nePuSrhe)bATdkqKBu4TE&W^?jWl<_c$qk{7zK8P!`n0bwKR@6m`*LpEuo97-DCO$xfx!rFbomxoVn;vIlKG#!CpZkXhua~^WLgOi>zE~nra3#2mZ9!xLgtjamj@z0_eOioI)r16(FTIbkW4AK`aeqI-<)p<v`>vNel~S6y9r>WYcxkM+r?OAq9rt&ph;vt1O{(@){Si#_lowX8)A`E)bS^aan-4OjhQlW$X>jV^RU`g6HfW;79Sq$pH*8IK<cqQDp7Dq0bdy4ujBlLZpn{=kRw0Xx_k^<~HCZM3uR_C%%;kje_~TBpVAZDBVR`71+XE@l^r#XYsgXs;vfWI7TTNUQGLGIlTOiWBw|m2@@|r&|@>Wb|nBHN?>73Bhq#Ivnd0eZ4`kj1{4bENDVVMjHJm<Qs194Y2qYo;>~db(hI^T+{&fmWCss0lmTAiX?_5T@cXaR4>ejz8vCG{E++8O@Vv`QKmJgI1-isBJvqU5Y}B~$;TkYOjVTU~8k&8Z{LoUcaGKIZ9yh8P*c2>+GBH!3CB4{Zv(UTtf-#z#?$NscB7~&IkQd5L<pY441cL$UEFS<AIpmbDjyN#7HL}b&YGxESo>-7zY_${*q$%PhX#LX4_Zi>h#-QUOrj<QNu!u4bF#BNj2o<Zj%!SVKL)t>yH74u%y$n|;h;plS!S;>Yj4h~SnYFStYBykwJ&%LL?d@5_?(bvcF5ce4{)uM({99WK4dUWS#{2Lddbt452ML(oyY^rPN=kp;zmJ#@Ad-<6PYZ4$F9+d0w0HrbT!mj|x{Lip5o?lt<6VO|Sz|l`<>GBE=7;>H7Cx{2ysWrEi0>sTTo8UXNg*1eB6L#RAMa00PVh$l$(=LYM_f=>-a}gO`qJj6;TsDr;oi{1?fHvw)bo@30-+0KLm%{vz7HD9?S0|k-;3nRzqv1f4<kdmC_{ovZxVp?_%=#L!32-2@3Ao+aWL;CGTbnJHld-KBT0n&re5(e*v}+3WHbMh)-OaS-a}+a2=BM;XF|FErk{cn`#4YEL+g-`%B<04r~7)7cFR!=;vpJs<KAPg_XUjin(PHYezw`3wFgLKP^f$Gr#0bKOaGIe@v;~1G36BqI&>-tkFy#arFN9JX|Wr|@{SmBFu3%E_xIO+5GCmFybrc)>ai+uVXcsvSMt8d`(MyjI-Sw4pm^ScuL?M8^<5}6T2VjcYJD*Tm;bf?I42!{_~D@R#6tr_4??wN42=>-^8G>azM&&fxIZWlr2WRfVJ8HX2Qe@38(w~CD0Ni<weST!D8&xNOE>H@c8YdyiJOXi6z3;(Q&C8FvzF4eiPI?NF0Z^J_X@owoK=V3pdi?qgG;07O6B>xT^GfB3eNF)As<NEW(Tnsgx)0%&<O>DDH$R4uF_9BL>boIU%^*u?F1X{(>G{1hP;VZzKc>McbAp913|gUE{0ejFLu=?3{gcFFCAV^E67_*)+&sP7w#3st3$Ld@Sm4$`QRS(3UH|pecpXu)>AifEQ-iW<O%EhmmbFIgl}Mv;f@aX^~ReBJjTv88`6-1@*O1T8P9${^LsJqbP<K}jN&k2KmI+&e#YqBx@Z19yy9icn;3cHqIidMQO!lsAWQ1w>E8u^zNs({<<IPy{ph26W(S~M&+tl@2&eTDe+RLOs0Hdg_9XP&L1Nz1kyT(<A-{fV-Tae6ClC=N>;p}7BkVo_7IzT%t(d~=G7DpoVKFgwMKXXfx*hnCuNdt6nT*;y@e_=omyky(2Awi5+i+c`I!k;R#P6t25q{Bg+y?=H@o@)HQfuB%H|4Ev;z=F`HuP7qW<=dMm|T<x^DU{o+?~J@0CdUby&zDi4?K}emg~lcw4MahfEtbmvr|8XNiV#XQM?n+fWR+MGd_qJC8h#4;ZMkpT2lEhjQ{XWARY^0Ctwj@&DkEm`~93hGpmJi5D(9aei-lG7DxO*D`(`#kr+^33zf!jfMLVwh053w)a4)l`d|M=QDigwaS?<i0Ugpk5&jyQN0H#nchB;{Q*synHP+=fd>UlI*#X*e{j|Es>t1vxLki*WAKi_IQoP8ax=hr4{am?17l)Ntgf~gY6o>P_E5=Jj4jq@6mcy%Auto#u<`j9@#@SPhkj6NwggxhZ*t&nVAY_F;7}lGZFnK&Siv1z1L}@xrw$}jEeByikXgKu!W<Q#&T?ZJ&WQZ}5LJST7{k+60v=_ax7hY9Bd8AhzvBkjIVFb|pIJREK5cn<xer<~{7*=nBa1h-zF^<3&&1saRz;X$wYqcNv{vWzh!RG<LwNR}+(JJWWt3RMf+5Vh}Coq0q=OndK-_@SH^T)8xW$62(IGXrhG;jPKI&Q7h5?)tU{cvr%xm~FlH@61rU!5GiL1!P(LWALarItWbD!Y5r2;~4qJmrtr;<Dh$#p>xAms`0A8~6jA;<6{L_M^!Z5V3=(e`Ux?LqL`ZN0xuR+x=wOa<bA6EV2cvJUz>xMHcDkI$e=K{jkE+dU9;B5M5n>a>?j^k#Bi%$mQH3C?7$%WiR3VXQB3=h1$myYEsQpR$Ll+NiHt1naHDT@u09W%vNyi)B6q-*<Arm`f)H#cR#5PXCc=WtNh(^d{hcwHwON!JV5~p(<e#Uv!kQai?@5<zB<}FU_0#M;^=sP@8avdlf#RX)2|L*9$iogB+kVJ)mvL*J0I*n4zJzB3x!e0gP8HBQebwRfZ{&ESDLuXesJgU4q-SgEQYaw$$>Yag3al?_7U30>GZ3Ui-W`GdtbdmY8~&rJ^^C!_uTQRx^0$we7H`T$`spX?afxR#Z&F)S+?n!AdzRkzydYfEi+et@MN2{n%#Atn|nxQn{95%s`<B4u<GU(&$XXJ*=AcESyO-UWSgz)$?^%4Z4CdwlZ|Ie0EL;V9wMQ3Z}3cD&5Qml!M*+|4`H{>h8|3AQJ1G(zyu3ZsCXt8hBG7!>p~CD>sb;IgKcb>Y0yj7T{qJncj|1tt*2oZ*g96F6p@jC|6`kV)?2wud1|?h4;G8jGR`l6q>@J3DFqCXOtsG<kVLYAIN{nBOb3OfFEk_xZ$e2l>B|gUsb2}KGkMax&AQlC-BSYwa9yTkJ!wNJy*U6{x;@b^%MBeWXldM^+)TqgOH8nCpFo4wRieHNf_&9cIr2IP6yM5HwR;`ZsNCfS1d@T*ZYjWsXvyT>fi&MxiQ--k5R&ftypycL{YbOHV9Xi<m7bBj)7;FGX_Fed(a}mO-&$%zE6Y*NEBc%vuE>Ta6D~Akv{7odM6zl<Ij}h!kFQ<3+TPWHyS)OTgPVFO!`lzqm*v<leAvcytyju5Pvif^of2+3tBpywsSSWN9dbF@wAj+JEdL^G+as+rI$P!1ERU;KWu$ctzV3Npv@GXKfr3e=XXf)@54<?ohYA`v9~-sak$w0?>q!<n4`xa-f?oLp8J>lgz@RPO_{N(jdh8Y*FU1<6$5$^w(21xcdI4ALBU-^WjC>=&(Ka(Pd6*s@YHsINqpu@Qmc}x?!A1ZNW6+$TD}aJ(5s-&R+335+K0DQd+D4+eUT0&QJB^|#wxtgl-!IKj>s#j*ENx%hWT7(JF_z!bHe{e{zZwfD=o5^)d~uDlORRo;+&+=)_m0$2rRNTOf4V=8LcbdIzORXnfvBIwAtT)$EafDp=408~6NF{}qj7ycj=Z#b?TvBe9Da?T<EYL?frK6mSryHMXo$BvQSD@vUKHVdq6+)NA5>yE8;|whAYgo4PzHKprBaj4<=CEl!dD7ZKZl@hzL`yWevIv@JyGaC<*Cgec^-sd3RH(RCm50R+Dk`G;LIv^g#QS_>L{qQVIdh_hX21I0{x%`06{nil19&<YdSfWA%kknwQPy2bV!}Z3frB+KC>^_GY*vh+&22>g34LFQp;vK(J}#ALYXGyPO7zL8oi2c{CFQ`TU8L2gG)FRoOm>v;&)sBF~?gI+0RJpFxGQ`Bl)J+Y3V=0$N-12d$XSzYy$G+lWaB0jkq~>p|B!-5hnXBnG@C6yLp=?l0JgdK(b+^cOX(GR&pj_(=<$UhQy~$=P-2isZc;K_}3;^o7hv<(Yr%9b&e;IHGo!}o%3Y8u~;4ZDGMO6^#neinjj(R;X`|{(bo>j^MYr=xf~G$ba(9CFg`o=<T#&<9W(odaBJ+d&j^9+)9wy-DpP0#0xWXYQmC24K<RCj{*H-F9Y)X*xZr5s3F3$z?TQs3Y2L9<4e|1YOx_k>C=`IRA<fubH-@@Z{*AAylSx5AmA$Pes44Z%7?(RuqG1nIF`gZ3*|DDOlzDeUVz69#jKUC|Zh|nIi=45V(^)dAo+)`q_Oud+WDWz=T0N7PTSkdaX9IsDhVz;}6S08;#X?RO<&r2)wM{Fp&U!GwvWf?+!y2rI9K_z$^qP=_nLB6{80lsM8mukKwXvKw$>{zspJit{$hwB0eSYqmfo(nm4NT4%I8C9n0GG`_o;UUq%oWWz6Q6p!^>Lr3oD^6KzddDbzp<{*g{;&rbym+~WoVEBH0V&feXdPaF)4L0guczmzQG;<Nkqa!Uc08%{-gkkYy#&(YO=&_O_+?UtY()8P|?pEca#u7;}2~;5e3T@6x_0;mBd^|lDH4>FkO>l_{$VyUr-w8;_r0X4@&O|uMc3F>dtxw$Vj#!8ksg|(7FX^jzrvx)nJ?HHgGf7h7R_-37z&E^1yj=0c@UWg9ant1TC!oJaCy&0A6O>2*4sY5l9m~k3r=WpiucXj!Qo>aj31lJd!M{083WDMl*;*jeiEpP1)cdmF(glm1%<p<52_6O-T!|NOXY}SsdsmQsKZ2Vhr4tkSG*p2NpN>lk2#_2mkM^YuZ*;b(giU9a+Lt)~y+!yN2kWPWak?LP|16r}i>(E4-DR-|MKAsM7)=R;PpN9f_QjbiO@-#%=`=nZNUR^2^s7Z{nN%z+(w#4=7_hf1p7bst2_HQUywHwMebVoo^UzP?B(<jz#3bh-#kNxyY=2&C14>shqkvEMZ;xyU~J=nyjBcJh8yo1?v2Cg>_ndf8PL>KW(w0*(K`YJf;MmdC1}fs28d8BOF|!w(#%PMlIW7$(`s};BqDE{LBYPm~Woz49E%3Zr&y}ti6GMA9obI{Hc)z%`Q;q$4bt|na4~PAU(5AXHcxsChZe-Py<GGCgp%3GwXC<#rP0v0Ibt1B|7YU?HtR(k}FZ?yY?JcTf^l#_7WQm2q>Rj=QeNFSnFV{z{2Hn%P>{d?w;dt%aFeL0(Cn5Vw=FQ-OZK@QnpcE1WJ~u(^(nY#6f6jv&cF(vuBWzU8mhjPTftNpNvB`3xt+ervo@g{rqv91;j2OfHWR)$v_`jYjP)e<{6%*TW7~HoEf;n&=kow6L5=19Qd870Hk&M@Xw6y3BS!an{{T!%!J<}h$U8~xRd8i;bWi3CJDT_vYRQ)K6}&}o1J86^c2-)9`F_r5`@l{(NFV;Msb&@tmoG0JhO{D>VV+jPy<HBpLhb=A$>!K;^qkfLgxq04a5uPfMsV{c>pR?YCHNo<EJUsv1=ZNRiuuGuGkef9C=h*0*4n_0EdouOMpPW8$#|pI1j`sQim0DtG?B8fiVvq3PI_`>UhrFYOdGUT>!I#=R#nzNF9%++gq*rde_-D<FvXEnpUdbg8ywgVd+QQg`l!Rbvy=dxqE1wiWkDtN&)d(_0EPHmN@e)fkP$gc-G#kw_QNg(firw6btn8`saLkgD<Gg!iS8O`FUP2nLuh^IFq*ppgi(0y1N_u<#bhLh;3THKEOh?Y}Z3SXtlis@-m*A<YhA6DK<s5Ol;x_o79Zjx@M$#9VnS6YEyC@oe@xAwyim(`z1IqtK2&GT0k|C{yw&3R(3+3hoUkIb){mdD?n&cce7*}E*8E5jxKzaUeG1Qz%{lxUyA(D^8Ju(Xz@&B@yLo=+JdO*yt$Dr^2x{pbeF7i?+vb4w{sM;oH-N&37AGU(4PeSy18`cy*~17v&+=EXNa2{G&hkvB$X+3GO()1v|54@1c((G!Qp?BX9d20wel<%)pTCyl+1Fsk|cmwN)n&*o2})PBm+jKByEw7v|$0sdB)^>WS6OP?-}=iyOtFJN3JJI1c~adfpR(B<VT8c1g<<%qM9y`*Kwq{(c7_mWIFFCG7Bh1wxsg93xwh2lW$J0P@Vg6FwQ_Nd%7E*K?Xgt9ETiJZbNoQL<Y4Vv_De;;f_VQzWYe^bzb2y{#VN%C}ehU=6|Gi*kop*>rrNDyNg&oEOJoFz&J}-P~2WjmSO2CROhZvC=rRdHG{(K`DEDMt|Bn}d_*>ENXku0BaxnC^~vD}l-pFYN{ER;QrXzRar#`j?SB&<iNtnpL&)i+l^Zi7-=6FRj$BrwoTcjA-HUZ;qHXF8%X@$2g%IDuFBU?&XP6ppQ7OxVM(|l=*DTt&(;=99chncT_gT|5+?>N%9$u~xG4qyMUN^UD_QbZm)NDUBeGKSK!ngu%G<d^mu;JB~hhr3w;<BCJBwEP*99+=^An#_gX)eFHJivS@q5BiWO#`Ca)h-XyRjy7hd180Wfa>(m6BCQW%a;&>!#vxS2RYU36rt$|E-pjne)btFFDSO4c6N3?H@3Jw&kn*h0NL8H^SOD<^7#`-X?=TmrzJ}aqqr(gLhy7Y8iLiztv)bQ$wYupp&`OIse*idUUT*341t`>4(}BCIb}7~(ey{So6~8slM%*jAh!>nKSnoJ&!-)Rml$fjdU%WXFrNi!18C8JPve5l+j%;Q!jE@5=iu-~=a?=qk#EY|muwB~SbmVti=2LQbOGr*$j|J7EN8lqPNM`g2lPFeSPrDss>gnbsSoiFe9L<S@TD<H{VBe><i%AVR3(@-_yN-Q)^ZKN>zzA1lQrnGm7Qo(?$aG~?Rc#G8*bSyFUP*1$5yvBp9X?Cll?F7<*D9EOf{en;;7XOPlp*02LDw-WU_{!)Xd=qIgK%5hkp``N72lO>Gta|N|WkT_K`fuyc_L^)^VDVO-FKxU{mXm0=hBPJc6dF<_~lx+@i>7q*iCy&-Qsua}lz9PK5gdhL%#EE3#_t+|c&MdWHvgj%xM+p<VAAJW<Qn%N^X=_1^g8fM`{-Pt@#MuY#%024v84P!BU8`e|BCLEyu1rX)PSUq#e9&*c7@)pPx*uvQmja+c2@En;~hk6xZ%&7wBz$;86gy>pRvE@k2;qVf0fA%kjp7a>eUcne*}U~!pE$#G1<sY{UME@K&Zr@z?UuerbGS#Yj7O^PAb^4e}+GHTZu{Vnn%0}P9t$e@VJgRB6!@*azSeQ(#X_}9z$jd9f6YwYgVgs{+G%xLCQ-7{5i#SiQjuN2BH0~o(K{#JuncX9&^u2fu%HCX~jm>jh!#I7`cyb_Ekd3?T9oi^3UG$&Iq_h!L(@D?AZKbfNWSiMcKL+09pzQDK2VOWuhd)F3Ghy&V&e{}|?;n{71L)L(F=mt<}fJ6jE5xyc~Pu$%xsl@S*(6QLRVWfO+u5(}F2@=-ul^OWs)LT?k&8;i$5Pb!MO!@FtpH`!@t8?o1845z#@+-xugp8M|&b31L{T!Fekt(crW#DX|t8MM#wsAfs{Cp-o$eOc@Qc0hG!pE+yG#TpIL;Nu2xGLF!lA?^NV3iz*jsw((PyxG(-`AMYD$L5#v?-UHpB$VLr`fDj%E6$8_^Pr&E#3oIyH(#wR#T2lY124V_0k#h4qAH6r#mLu2%Tz==3}mEWJpA1v@>WG^?C_Fufa&DpWUX8t!Cjdb9J5>@Kt1BE+Qe0CFhHbKA}OMuq}r`eD7$Kl9>&yppn;+gmZz>NEqfo=I9uf(y;)$lcHfEMFo_ah1OBTq-{uR${-ZPEt6g&l2?OFRFRG45~%*QH|Fw`EA<J9RZ!=(t3P}gZ_&MwXE$#XU69SSoVk%xAc;j;-Z=EW%ZX;;BK#@{7wY_9V~lw&rjZR)VMBn|xv8P)f}DEugwHm@^ngU86pJm><zEnCA9oeV4Nymf2vob^H*x#9pkgg!`(SV@=0ayR@s3nexSwWX-cV@>_*EwMda>_axfBPnOkHKeHadga=Z1SWPEduC$cRN~sW9&Fq$q$>AYN*ub}_YMCy!b!CD@@zLvTG5e3<#Ai=u5TN`*REAqyIcmWBfNP=PZ6wIv{#Ax0lt^8m*hdxlb@P2%VZ{s_7ZR2HC;MfuwKkN`W1Q+9r)jl5*k{i@rk;<;Zihkti<IvmiAN>m-HV#J7{g2`+QHP|1>Pv+73qs?~raTo0Le4#lnw7I#}+1%)Cx(nU$Lha6@^>$~o{pgXa6t+r~+j#t_+g;y;a#RY0+Ab{FoQl-g5&LuegURh~Etj7G9hq3m;B1<3<Y)owt#=-;Ki+)QdAz}y#UwF3LHZ^N62E&O<XInx-3Ma#f!OMp#-@52rFfk%ll+(njDIql*r~(V|Gj>PLX^~##Hx4HPjxBLR``*!h9ZcDImTYc=_n{KWV{j&Q1vBEZ;%n<`%^+8f96drEZx5a-oz%GRuo$K{kb#i4zuo5mU+$Ywk3N++q2bM%Qz3_R)M));La*=SF>;ovDvtf1IWy}Lu~aNbLMsqHu?^8?phYO8G;)U6>jZ~pP}9S8Dba`UFNyMc2{PIbV!uC%N5RbE8*NAN7@9{Z;@2g1VjrZ1pc|hAS6)NLf&uZYM|6vRIAl?;t^E~akUF^EvVTd`Rwi&uj=kwyR>h`HCyd=Y5z)aw%ZH)Xw){Uhqp8wG>#9E=YSt*h#Hh;Aq#KYymVVH-R7m+`O-uVqNN7A&0)9muzBgWUb@Xox7+!K(~PC|KSchA;?%qbrR9Ln+q`sJFWu&)^T59*p-MO&;(Vdvb6$L&0q4^9;SR~s2UJaF2^q}u)L{gQ;0L5dXyq`a)!Z=m%)}*aLZGRJ9IVg@)iQE%@#664_2KF9%l(UAom^Z{((%h@&yL>k-$vwsXfmCpK92(IA5hTgzCZE9R4hEO-rQkauR1>5ntI~nMO`^c*M$Q%J$rHN84J=Nmg|mrs}1!S^R35BsfOSB8Im$RFkSj<piRQ}+|9Lu&QZ0?xKM?XECxVlIDJjiif4XuHKOaLRh3*|Obp5^#wwZ$f|#Y1{~H>H;ylExM-EN7ddkhosApBgjZ1MjQl)W1O;a}G0Ut=b`6)0UC{D69aqhz1ajX?Wk_txwaWs%Yv989snX+AG<;-wj0w`RwP~4o*p-i^bi038`dF6hTROM+AsKoiIVno`saHYB7n&J^cmFLn>Vap}Lhhjh<2smn+DaOgF^M&HP2OOv|LDhvyow4aWG2?6a>EvrnU&PlpV+XrpMYoq=%{7eV^q27z);9bBt>Tm5)+}s0{n-=a%D*uyDBr%?BL2qGOYrv<sw!1+KnUCn%ycuZY5Z*Bxx!6J-s=ZU&IVIf$vI)MR9jLz0mcQa4-wWw-o*!cPL3HnR?P;~tT~y=9Cl!N!J>QuAbpW3ae-1Pn9!*?7%z$go$<s0cE);;;AA~aUno-d$OSPQEUctEC)z5=*T9ml(vnr}^5j}*Rj}L*ZC2x6gk~L)XfNJ4Be~dnz?)_XtbpKXn*6neY={u9QL;eMykHb!R?1J3sDfe-IrImzy%t=oJp;HJ?wQ?saY;x?x2hUCp`arGI{10W?5t~%WfLzNraF^mqP0rUP_)-{F4qfO%K|1$3SuKi@_}mgLn(H74v9{{?wk%LD?Z2~@ED8^oTM|l^v}pR9a5Z}j_HdyJ=qH{GoHd4hGVBqN5SW|RL<&Yew<E$EY0X0>{e4Vsx3s^q9(Y?sy5CU(bp47$bdswGV}kmS*kxDqh^N{sKb(Tf#&P>a^Am{9mGYLD}Kb`0)|z3uJhHx(%jfx<Ak(TZXWe$`ArZPKXST!A(>F~Cqa$~6|ZkIF=eteCySaqRK%i}ex$Rga(Bvj6iWba!iSSpF};{od5aWOU16{4dO9fRP^jh#yA->3&u3nWYiKY_UI67N77~TasI%}p_;-p>&7E}Ax*V}J_%~x`D5RA;{LZ@QjxJ(64dWN#?L;-3I*68bm~eciu1l%8{U=iWtGuNSOj&vkTUU0_jZsJdfl%L)B_D~`lT2((v)l1T+wQ;`OvE81KYa}E%mO%g<t0v1pGba(T!D<O(62$a@94C(rn?)tqELl*Zbyb|q8$f~k)n7kI1UtWDO4C>3DqWSjG8CZyR!h#b?&ZJBK3%;s_LAdvGIU$O{E*nHs%v?bDnsqL7H?VXd`6V8t{Teg6}yAzDE+I@TrqP;W+yq8~Z)!iwM!to-6dALNlw#waN&<LEGuLVP>EA6PP9*ckyp?bHb1_Py4`iYOT0psnHdH_$U+|lBtn$DVLVUtZ}-1uR3SZifJihdQ45X%xonSlgUfoM&!9AYV1-NkgR|=21TE5Z&AT7ST%Da<aKI!Z@cs++7lJIm?tm>v1J4Ry>q$n0Ori^;jMJNym{H(<W9S+cB|clieA@&TL!E$mvI`38ENf`hf*Epd0HSj|5=pken-56{6x5|AJ1VyTDsL#wwxRto(7^07b@r%*`g{rS4`S6Ak4s&1;N<-(+FpJs<%%y!VNLy5S0*WXut)~5ak~=^8sP76p}c)amyduS23G!3c^w%$PjnfJxwG%ag})?3ptJ2@JaU09XWYoqzT!)Cx-W!m`zsnF`;_mBN^GAlG^$cQ>q4()Mk@m<YPb%p=T-$(&LrZvJ{S?rq?%`su{-FM1;f){6nVC(99>z=zg{jsrMWQ-PW&!j<vJg#%P$^6`eK<_eJv_a}4>4uQ^H;q3fNT1`mlX!Jdk9Q-K5p7wQ1QklNgh*KuEll%P8+?xV0X@ANe~(<ZDfA@BA8Ni(>UigXI*hLUQ|n>E^+P<vue2t$-{Z-KxyDf+XRTq${<?dcHSrdh5!v|efMWqV{e^0OGnq`~`}XKmVL6@?z=3nBfXNtpW-0M?lJfqPMUIpvch@^>j#uPQtW93GY~0utpqNX1=F%|_$rrl9CVIR!<b0tyQHatewcg%lL|oPw&bPC*MO-jK-(Zt8-ekk;k>r;`gJAm`+B4N)%LK>5yb(j(#CU4X`xZ1dH;u4}6zLoE|^T`+9(50!So-})76Q;|=qGy=ty5pE0WcHo^5bN96ZSFn~G?n&lxf`p~66x=DNC{5MLn;i=Bnr_nAM^rzdl3%8lho*M;-kSIdibH|Yu&hQ;axK&1?e#`#^0xYJ?|iw{4^55FX&~>TeH3XPE@QybLEQF2&X)RsR)eOy3WZ#`)$K@T=UTR@$}dorrSdI+nRDvHsNNE^0l7f`mLW1RQ)z2}a<O(Mu&k=2>4uCQhQ3%eqd^vsMnTfd@281rZYDl)*D?gKR?$ee>RJ*wFO#kEU!w<4IvWHLc27lv<S}#Jj=gYO`!1f@K=F1=iLd=+v~4Gd2dYf8+jaskm8ZqFBh4&pbbs5OEMD^x{x93=8&A(~DQ`Q{)RPq-;g)8%$xdT0Ovdy?TEePtPaDsU*=OwVO%48@&|A^$HLxi@Gx*W&VZJ)r-+Og<aj<u~M~}(TJ8~lN?cV;cPw)*nRe0~si?8-x9A3OWJlzvjGyu(sXl=d*KE9T#ZQPm>q3PAV8H&Z;j|RTH`DL{CYxsEf)vLYZZ>=U=M}4n{TeS16&dc`J8{})!bV!SnSFgg$8Ai*6X{;J*sx*D*%{aQukYtF@Wc73O_m<&y5to*;!;UDFZgUt%lfy8L13#&XBwzeADM(KnCN+~bSahDd=5t2L<f<*&c~+SP+ZB>YJO{p3wzU+z1qH2@#f?PuLo8SFH4Rt%>{p_PRhl%qqfeiQ$`x^KDVw6v7KGYuf?kCJySjF<c3EeY29!gsC#|lXHUG)^T1{QZpb+{9U0ttLW0nOIt4w*+V*JF2hJIM#wQoiNEYDS5U-v<G0HHz(3-O@RDX4S!q2X*0N=j5gc<C2jlY1Es{M(};mBKZpQgNKb$aWgU9s?`WWpP~FfCVncK{8sNJ@M^HY(jWxFsSU6;s63G7=XSPH{=^H4sld(_@{M0I-13Oq>ji1{zjnk*EHp9@Z|lPPsW>QJI8olv->2{wcSz~pM644@#1_JbMVTaClX%GWQ<Q`ac!i3s5o9`$ifID+PfdwgCIP-=8i%y`MdhtAI`kS-TA}czN@WS6CP}h)HW*D{yeMjXKSFiBq=Y4Qj^g08<v<R7_p6!j9?xsKC3n#eo?DD(f6Hr4pmZf@vQma;TM1YXFt5F*8Xtz+w<T4_M9f?Z-4t|pH;FQs9N*;2n?`FCAT}2_EC}G<G_PTRB^}j*uOlyomMM<jsi&%1|-y<Rcgjd8B{~>KG`6CG8@yg3u2fhJ+&<gP6Zh9Ll00YYGQJo1$=c8Q1}<sWf)p$3B`hd2ED7)c`w8!NG-d5tkH~va9u|c1vmk6^C_XV{gv1A$6(?4eQnh<=R9V@G^#yu)&D94CYr$?EAW8{qWVMPUv5`U{7Y1clS;ksO|~nqD4bBGJ`1-i`{?#psYm^EyK=;j(kt(3X9$^Q9-)wZ-~)Vex_A0=|6=d-^!VkouTE)o=X|f)h%cE0)Q*!B15oI?PF1#e5cOx+tmf}$emp<%$7F@=jmOo>89fFKE87{3&xoFZ#-IEtU8LPPEEV~oHUzvj`GMPF3iDAR$QUD6gN#2j$d&W_z8PQ1P?-k7e(9%s059l)<xxe*HFG~%tcp20@d^4vNO7-1iphnwx9M-4;}DAIJNtrkel<=7O$CWni!uUh{ioF(36N`4)>oWnN{my5Cbh+Q4@%@?5d1e0OqW4~n<I&zHk(aY2vz;cTS}!lg;_;F4!rmZOz~G}78><WqsvQJvrk80%{gkLpI4kF-vsHXTKOu3W>ir+tNP|Vpb{1Ij;gTgej1M-epgdK)%KwS^0B`NGL|qPe``T5sK}GmFmrkndnG!1@pR50MwNHc+!T}Y)ysp!<BOBGhx;cgD8vsaX2C$KsNFS`YysGG-4=?t+ii^1kI%jO{Fzsr?NFS``S>2~DY=?|N!2Sd&XWRbN8pgqI}-Z(Mk#dKUpWx<9pLRq9V^492q23P=m9Py1|Hg<aA16Yi3B$~6rPcZh7*Y$6PO&TT=Wo$slB;eUwBlK;=bgAb!2_PcK}3RFjPlbUpSibzStp6R_zK!H!1Fk9_&PdZm2GFw87YLa_p30OqJ&d!3|u#DWC`>o1H=K6hJ->ChQqj&qFqLKyA>S^*ljB3HU9q$@o5LwY9S!#CY+b7>C+iwDGjH(ari`BRW>qa~Sg8P7(z^AV4^}n`(5o6bjHYB$hqlC3UPom7<YuTndjG4ox(*6e7@IB%-gS1DJ)$n&igTs!g!Xasfhhnb=-r&jCihFWP?WYS59P%0b)v`D!{mQX-JPaU9un_=mrhI9?D0n9yUQ6zy+1h~x;%X2oxpsHIrkYL(AJz8}cG!Rij072?xF<Yf|UJwHX;#Yj&jj8zcJfbdG1Z7D|VI)*VLu|T>H^;f~Cg^Vv|n~bu*w9q~0)$y&+6_94Z<x7NL31yFX{Z&wEG3awraU)MxyPqe#`f3=-&%R7HZscU6LdWYagHC$qs#&S##sXTxWb}vZ0IM&BNWW&GG&m)V^E6cQUKrW?ARQ-RvH~t!D0fQMF&o=)bh8|)_Yi9mS0>LEAyfB?Y_{lbE`{msh#vP^0+aQWM~>;8Z203}T5FDAk`n=JHO&0+k5w_hrdscZ85YA;(UM-}z*&Hl-xJMGKBXbHH_G)mnCT1Wo<P#)yCdd|Yi~K0gITD9r(G3RJ@CT>pR-tuD7$W|Y3;2{Yj2h6b%>G{TCk)K@J{PKL0X7aU94J7job$iDMcBbE?8s*p7)sO*tNX!Qi|=qGhOPf*-S6MLl-*Vg8{#R`U^RbBXQsBlqjWE)b5n(nMzOoMgduf*tim!(-pSLCV-^lE2_E(k$s(XMOMU#=En^p>1(LH2%Wl&s)mhXnoCQ+R7D^pCs=n8miw|GVOYq2;$G)_aNu*V@23k{P~s_5KQ>Ec;Xc-6{2t`eh>CQNjZ##K$xj2^++G5ib-8q98Hk%#%LqY<@P2A(bYtkG1vumlNC!`Jl#nRriGBJ0?IN~NxQuI&_GqoQmXQ&Nl#%n)@(8v2loF}p`_^)TkfROmmclA-7%IEaHkdL@5t%rI>cCIEV9ex^$}*kv{eg{x9@5C;`Gu{VVhkP!d$``E&}?eOfz6IvzsM+eLXg-ibZ{&%>0M7&*i6xO7<}4>j!=D1qH!=_;*`p<(P@R|&w8}w*duiBrNZ!+Y!WygtWYD<Y&np0iuaD5<BjezWKMT^C1xdOZ*G)rLA>^E*$KcP`y637m_a^Zp}jPbW4E#?dmvwz{u1hQ4L9Ez6NzJwSgsqL1=~l2q<D{5;mJKxVT)J(7OsQ2<4na2FPU(%%XYji=B9@&jMpl1JzB6aeZrs7eu<AZuzd;0F^@PZ<3S5GP|IyB3RJjRU37FKuoO-vdX|DOyUkWPqYG?{CY8XLe+VOwa&t+P3+I-=>3S$5x97G9Cm%R93&1czgr87c^N-^sxZY&kHIwa4r)UDvxi22~`s_1?N1AJNJ_#xPtB>X*h-dlxDMkROK07+X*T=tob+mVYw}|xLO>yRr4=Ul}hE7ps`Rb8+70V;_mHR1w8p^0nPq@>O@gVA7(W~qH3m%KWfQTn+$Mj%O-cwEVf?SG31n-F#&b+ZK!Tk^LF&`N}L9c=(NI=KIK)&cR^}_*(4hdkJu9Neufe#i<><?t#SJMG>PcIPy31sfE|N9wO)X0mf4?O)kNMOjfrSEsHMX@M>o*MG47ku;sP|33NlM`;tMZp*98wye{z7nLPmsRlf9^oD3B}s4@%IKXx7;ZLrvf#sf2>Pshz~1tj+N;4}hhLyfq$eGX)VVX2LMhR?5GYJiq12wPxxKhU32W5T9{t1vg3MhA6$kz09GuTtuKAJ|)a=-=7)jCzf^Y{k9xgQVfKG#uyEr7<{4QuSNcf#lSzVO6;QkRwjjq$X^F%~pf&Yu5Vj_Q=RZWb>L>Yn{?twta@LChmE&%Y(&PC5=i61ZM78cQAyV41y<SI;g4*fvZssL^=uwEbEg5}6w4p4gz2VQa!#g|?PvQEB1J$1W}tLE^09HW9xs{CJ_TpS!e-}~wnmO9>heIoiS9Q;ni+f@`=n&<H40~FC{MhCVqNl8ZsK`Vc-Kfo#jGNB?w3iL9-Cm1U*>p&d_&JM=e1oN*+w|!k&>=vl~ngpQM6m%V#`tgwvK|+*ZOYjQ_PQ2*Jsvrt(Mt(>z7_5zWvxUO@%~C<|8h_IXgMCJE-yg6j6c3eYNy8y`n+;-r7}Ipunu3_X9th3$&C<Qw0LG~@7X+GD0HCtC#0&TA+d8Y<Va}Ie7T>{AfO#O#(B-}Fv+p>tI7*WJS^Bn5LJ`5WnoSHqi7rhF=C=&WuqsA;JQ@ypK;JupLlwywgsK}^RSoHP0%Mhj9t8kwjXg(Na+Rs}iG2Iwg&!Swsi#YCOn#1p+4pe#^sFFxi9!R3jVqBxqTVc-@6m7=$)hMqkNs&Br#hJaIPk;tHSMlz@6`?hoC{}dR0R2-&DOd0@ZFJmGq07s_7{hOkkU^x4pK7(uq1jFqQDC+Wf-K%GkWO`ct=m<#4^)SseBExwUbF@()uv1o5^A-7KBzwO7(87)CtVM(a{VDi#7pRD%wgwd8D23yseE4$H+_ei0x0+lV{M-Pc(5q12u{is7z$R!ks0lTOgTpV{*c06>uL1UbUPsx%aY|5`68w!*#dHGZc^FJ1#9AXGT=X7$0AfaJ=LcB>P+vBo=CNVB<hcQK3b;5zUhdj<dM=!jxH5N+y)1E-E<Mo5s~Ee{TAU4+07vOqV4rM{i7P`k~PVEPe(+&aGHJUuZeo3_kMMFa7k{{4Ll5)u{J<ovZ@u(ki<8;mtw{S4E!Lm1aeYaL+GHL+#?|8wA7sIFPt(%<K_RolvgRga&US6STA7{M>O-0P-F0nC1IOzN8<wqmEnp@@BQ_f$TO8Y&xI%(a`K6jb|kyZL?zd+?r67`@a?fq?}$^hTUd@Cn9zc9eG#?@A4${rpbtIP-2@6cjlgd8H8wWy?{j@q=+%;KGkdM0lEyB1K*$SkE75RQ)#MSi+-0I)P6LX1nH6}Id^0?Bz|>r^af94VF3z;^Qu`GX>JuTT9oyGCoB2Ly_XGOhFh*xT9AAfpP9~qN=Csjt*ZJwTZvs+cPEQ*HzNZI>G5oqrsPF#JSO5EK<g1aXg@-b1*<(DxLoLyvfJ)XtHCp>Xm7FHzxRv!UeI%^YkmyvnqVoDQQYk^S;lUG)n$`A^eWSWE2cSWOrvR4RxKRKWFGeSK{tz|aq>KlCbZ8{Rm%}wGCk>o(OKos>WW(Zkw2J?{Vzd_+6%q${LU{S5N?;a2xODrMW8~SxHo|`lK)%;`UtyL8%=f;_dU{aV)l*S`#SJ%I_wz_!&v>@O#ofHX@aHULBA8wap}_I??C<j9bF)%UmxS`Q55w(YR0ke4dy341qxKpwbIiUoI<C;gyO+UL4sMR^NWp+6BvotiJYUDDfWV1)0UD}%7%|)h_;i7z<O2%$;ZiME0$sv<s{_Gr&1*<xWAwg7k?V%b0p`Qsl;4ysTSejG(yg)PQCd!%7VI!fKhr&wJ>_|TwBZwkSmC}i&dzhXA#8ube*gU%Bg)T2Q<?rBu8<zg6$AP%k&OX_BQU|#&NCWs+Jm~ocbuoGPn#qT8F2xAwQ<Errp2~Q>Bp??<$5uD_`ssw`8YrlWv~zd$Q7Uk>MWVChetRZl}}2`?Jr3TYpgP6qKBol*|ySJvYLt@47j_()JsH-B{27wIxRzlFjw3bk|YZ+Nk4oIt%LP+jjzsQH5%pi@S+`sMMUJdN2oy2YoTPuL97uvTIW!M8~ZWjf;X<h-L`k&MWibsR^n#t(S1-D*%}n0GZtBKsJhj&^Xn^K-oZo5bXEge5*hKd3v{XXrWomyA^jo43t{H9l9{2#j2jz0e3Kr6WHO#qqaJL^$iPvY*~Y?*Q^JQ<%9?F{AL@5q@Ml$7Jkpw7Jz`Ut-fh{BHuyko%UO9S*WjC9^XL_U$pf7S$ypuZ)<UB%`ilr&IW&WokFzp>b1gGKV!b(udNeRei*S2i{=#_Oznf=4PrBVofzUqD~9r2Fo3b=gyYYXvkj;0KD+ifxwyGZ5e*NpJbbMhL)jON!0XFg!Wk{&>qkheh}#=xChgZhDQ-F<Zsb?h8W@@qudCIrWjKtqr>iwQ*@{uJKI_Yku$2SaQC0U-L0}w?DX7e|`O87IBIa8I%T){`2vhWB3V%2I(B$M*kfcp-0JTvCK(Br4(x{;s)EJ#K<M(KmT6tMLTboGyR94BJqcx+mSuKkFNp$Ty8}+Wv);q1TRZ~+B)Y3nvV;lr`F||&G<W7Ep=4{+^HM9_y2CGd9U1zfhXJql7SQ_2}k~zAlIw>G&=Tyt|kY#V3*IB3K+T-)4)A9Ue*pFaBT?%Hc3TnRPT2meR5k^qKe>vR84PT6KM7#HUBHhwb^vZ_DVq`eAmz>C;bBq83H@FleV@)#6A#t9zW1TSm@UCu_s9WtaqkH?e>1x=8Fymz6(cGy0v@yz|i7->hx2A6J3|$wM3C3+Rk@Xg)(pN7n0}K|Q7u+j;UTT`Dv8m<;5~ZVPEG_2FVa>(@nON_%^+H{OmkG0wEIHk;VufVkLcI@_NFB5uObR9mMJ_;Z01jF){}-%U`SGtR@&yX=`OK-Wcu)GrzswghRLq)!xh*0)uLjIegIB`H?{R}-`44}`u*x!;ZJR1hCW=(aD7ra~V413B5(8|M6qBS-yg*I^o2{maW-S^8+5;Gc!eJrEv-Vm+RU9I$s)nkT$tPky*;Uv6GUvLyL>l-h%-5IU_v9jh))w8%H^i`Mo9<Y)X(n=nJqVL`p9gOnoTT$HKc>ixQ6+t(32q>fOS22jr)u4nU&P|=0I6H5(hp@$(E<xvSuF&vs{x;KC|RHBca!8*H1*?j{x!vuSlHz(9{5c*h26lal|}<?>_!h(aWm$U(KG<%L_|SWFwCI$rp_+qmmdG3LjVBuEH<|N7nOXdjFEp!L1b@a6dJo3V)wwmRePN~MrcT4NII&B6CV^?EGpg*r!RQuX+(;?v<tUo;dZ`o&o11Ng*$d(?Y(TRwYxiPv%Ilc9H>rhVPi$%4rp7og^d-3*Xz&(yRk(v*Rz+aaZGqPp0)V0=Y8?p>Ti<=)wACYn&%H|@U>q2b1krjZ&E-4dZM5@$sT*RdM)!i=kAWm{O)<JI2JE4GMCL@`#eWi5WgA|*XNQi-O0UL$#fgjJGs?Xv(xTuf<YJ4>syc78~Fb7CH-hU>fnza#u4poY-C}4WgMOv2Ac(Yu;cKzlFzY=y{(H}Y`3gQ?;P(ghXbw*%bheBS9DO&<FHMVOFrNSA|Rh3K1Dj8!~7hmQnY=?A<>Bu4Uoc?+oHSBSwi1GH;o5w3?`SFc*I{W)l)O-lFKF*7EPW_(O=?%hhVB$k-M;L1h!vse4)=lSBel*LqKBQ=UFr%pvx}%fq4`h6gS-YKJn+HG@T~fYiqsPeByikXgKu!CMfA^*8u_^`f&(D<A1J4i_-g{#br0UgB*E5I-J!NEH)Mq+r>$R+i6jrF;U?ihx?<1WG_>6u#t$<|7hUTvhD~Qo+PK-kC0K*@%x2;i%zKlUxc{_(HA9}!nQHd#Bs5LtNABlghC^o=8P$Cc*})vqblwc-KxPh5-VdN7FE7nFkvxi>112*dg@NWvG>YWk_I&QG5|Kkbl}6%E}uk4x;h548)tex3Zht*murdPMwmyWIU))ydW9!Nbms?d7TLuqTshT?j_NW9ITE|JqU?>d#Wp45_C7K2UZ`A#tC|b}sUnF%Z*m#13y%cLY|@egL-On5er>1G*JKl}B+aCS!);}LEOp;GA>UI?_{JS72?ZN@PZn?VY5N%RL@&HNiiz<1YIDFSwUQ8~cQuM7FRgHyn9j4{^1_?Bn{FJO{mICAVZmUCo@;*~!LKIzzsQoeU2>Q<QY;iESVyLS4WnjeX5*CFRI--@qoS_QE*u~C+L5oOV_zUA-s$4R-agdk8g~G$XVYrc`R$AA+DUGXn~W_-UffYoA?#&I#}x*{(3CkeLgM>VZL;WhBx;t%nK|WH*EI4>FA8M)Xl4b=?t!-RID8lCMv4#$_!F9{byA%3Tm%E&JM^LBz?;FqZn1bQVSxaV^=%R2Zr!K3)+s{nnrDda8!KNFjgwS3-PO4GFdlQVy86yueodNdt{3@-zvQIL80ubK01BvtFUq^Kt#@ZZ$Mtr*Syew7b(c`*yRxf=!(d`6SeH!6vtY3?P%f{cEFn1Pyd(({X|_qB5tH+~?RS{D#f!y=7c(6KNxFHxU>v0LFK2^QH5F3p@`{S#5Xka=gANbQ`>2u2DQ_+Xt<a~-+<wk>ontUeVL7<N9cOXdV`ZU_+NVLQrFHsMH2M-{cR41bO_Kc100vd1Ea6o5Y?jO|s!CusKQ76U3whEuRz$Ra1Cbg#tw5d0EsfmkZw5v3KEz=N0>I%-ws5=NT$@Dv^mzU(pf|`}2c-ydvGbYo@3UObNVm3J^K`o8z4lC9%88?z+bPqJ&b5PGd7v93e7qM-m#?&SGZ&3nogN@Xs+u2gaVNBcW>K%swlamsmECQ%YzOg=;IFyaWczg4sDbfE@j53y;=-Px@BzcDiY6d?m|c8+$i(gIhYSo$hI8~|IBRBX48xLwIy?)n_M<W1#It<0rjZ_dUmO$1lU!PKJ<6rw1p%JOubH*zen8^WOYNu=QfG}<V(Ea$s1V`JB)Yn^*3;_Jy>r(0u0a&6k+;*D3|zopuL3@frfeKc*YJW~-<xW9g28RBv3Ma*B)Z(BfDYUEN1pfr4Yu)*{0;rz#y^@zM!HRZ)e~{hxo!HZF2fFPxABj<pB3OOD*P)`t|=CTc3I3D4DgPg4;3>}aa(6|dO9wIZy|gQ@$q(XUG2cXtW!H)0^29zAs=W&URkFXlu~@Th@*Y@Fq_lRbMBihaB0&Wh`_Tl>{>36gy(AQ(X#1v1ogPWOT%Rqolq%DYjy6PlAcFVDDqCPfw~IxP9x)K9OyLk>a161edB3}!7axx^ITxQfzdkgFOA`71C8L{9sIlPz<2m}*Rda+;4)BM1Fg}x3mUrtI0U8T`{vD0Xbv9)03EEz>IjBpG{+O`_&4<TTlnpbhkM~AupysYJUoZxp{ZVS1`zlL7u3h2ygC2=t?B)NuK;2x_#?`|pN0+{lC)n>j0<Z?KlcP-508J)X_1=H*RE3az~(!phi1_mu-fQJ=Y!<;aau)SHQfV5^%cxR`4C<MA2?gjJ(q{2NYrWcX{hh#xrbG+_~orDfZTx(*PE)`4&ac_u5wR;#<#}PdB!G`D4~2@lOS}K82EGp3Ww(b7H`n-;P+e8_$4S_FR4O}8h_+%%k{Wudh8+6YCI?Uj&AY!zxbB_nAh-34j|;;8%;z#(G)72wT1vW>XNpEHK{=xsH+g5-5u7D36%eokG$Dprq}_?=y2Z^Yz4h@J~~HG(8ILt_80?w<}F=vLH!)&))g3Pr!!c9#`vU>SU2Ttf~oo}O5yKmG{xtmrtpaocM_O+@IjK5e<eRyh9`s+8b?ZLb0%UzkT1xY9plY)uw4KhnV?k#m~_83ZAM72KsuOHn{-rbC3cKOof?TJJ`(U307-MpZEGE1*@lwxOx_!hqZ@zlWvszaQ5UrNy(K9Hd_f-OD)fR`NI3v&r8|1%tTzv`Ns>Kxsi1{|{GD2jfIQkXy{bpCDS*~B++5CNqow!Lf`UTVBp-hpQb8W^vu?d>jy%!51~#jK@kwj0E?c-kOr6M=JhcZuspCQ%x&)UfU`j8kieYD}r{5f10IUb>s-^)n_O+wrSeIjQWWU=E!*Z<4F<!zb(u-0a11SH@6J*ilbVn8_cty1!ORr@MZ+^iDKAx%x2EUv#{1rYeVvr(1QmAUSKsJRs)y_+8Q?3^jf)0?QL2gmUZz!%{r3B>>pw%@Fkla$!o~IYC7q>6z!Cqq2hsa;BnBUrHaeo_2QSLmKd&^rTflwpeV0b}UV4iEv4Q~#$>H%k?2FLz@SjL8UGuO)#Q$3XBv39P!Xew{AhJpWdqcE!|BpC#)8<J_c(xw)Irqa=?*u^?ET&@Z&`hTNMA5tqvtyLR-$?;`yp+KECcNxfrCh)1YCYkH0oKH)3h!!}G*2LO2`@__1T)Icgf_|5E4Gc!UCbRy09N<nD<Iybf-49_{qUo4KOd5*#SnCZ~lI%AP)G=^B;?tV_Zu<>R=tgyLo3YSfE_fq1XTzI$R$6cmmByMz>1CJ&aO0o3B!y0d6<`rDmx1-p6v`=)Q#_!ZVd2Ihkf9@1MqLcvL&7FFtE&k<2UlaibP86jgJ8B*<-|Kn&g*KnoF$?0>%6uC1o0!Z;4MFOav0=XA`FuMtskN3sJASPkpEI`cFzYfhCSK|$wu-a4O?#6N>eHarC}IynZ33XNSKF01);bF#qL-SpRG>mPrJ6bAjkj!n&(sgW~FmTgmOZ&moHZCRiaNbR+exr3V>kW7j8qYxz@*-)yJ8oi>*exbjk|A$NX^gOtTGFnn9~;DP_t)vD)HN4vO^`Cc9QF?+aJ`dhr6kkia$9A?Us6xlkrKcvbO9U3Q;ORrRCT?N&Q-ak4XS)UaQ`ft(=ai>9d_4_!KQ!p+R}tukSrl&H#i{!0v^4NDXNW#VK^s2e^Rv(=VX58kcb4Qoh;{W>(7#4mhg{D8I39oP4)cv8p=Q~p5AUiw}2?rU!hX6R)c3_1t+kn#8>s_%EFUVQ1Nrr96j#bl}=qaP^_5#`xaQQ)kVJ=Du#L&_P4ex9$kE2{wt4BBJY70D(5a_Ne)$SL@HgyD;LY2zhmNN-@_U8I%C!4ukIu0keAoS?>bce7=J+DHw9Qs>k=Nf^RB$+mIH|CG?H#CQ68$y3j81Zew>$92)^QE(2e<KM^8xnV_<!7It67eYn`n8x*KK`qFZl!89t5>gd8fJx;v9K{`5P5qJIzuF7uBA}WG{WUc?16w(5${6R)h+=|F)l@#);fG#t%)RK;KH&e$-n%WgktB(N@AVZ~Xge*W2tWXM5e15pNt9I5Y3i~h>!Om$*hwHkWC=u~kpM}sT5IzG`?zL1wlBM%uy5yWALjhY`GWm~^-J6%G671ep0+d7)+Hh{BRnEJB0StZ{4#g5y~Jcx-`++|k%quY7s3GSWF6u9GD3eCf}3t33`50n4+HT6^oOD7j5=X3e)1^^M-{}?G%rs_1YAma#-Ngqz{pWEEO!JJ1z9Q_ET$Z;SQ(p6(bfQypbO{p%hX9=E@>H_8Nq8lYw6RXe{(}dnif>0y93%gZ3S`*0@3a6#!AmsUaZ?~huWOqqD>J<1Df30DsNJi>Tb0q2hUC7F2n@9n0ps6!nYA*2?6MoI8eXlR(FXUpl2);Z{3^%2<skWJ~F@0N9jEA%3v(@OctSsz11XNe58x{QOQ@1^YQwENP`OcVGTVifTtK!K!Pb-D{3RVS}}qxlnzcuRK&_8Pk}^UIyW@CB~db*s3WlqJ7NO7%!;2Wh$UX)%1%9oPI>XtVS=ZvP@V-799{kXYQXYU&K)b9gu)f7f-&^}v=zun5C^r=Tia!THn$qOvsRu4_$+XU3f@hvkCEB0i}dYqSfuk`h~?y<6K2?4x)h<;X3ShMaTp#KZFrl|yG<0zU^H%OU*uYLS`-Vj-Lmcwu<^reIREtvnifHNV})<ngr#xlF)MwmB4WJ8Hucb=V+CIDV3K?CU)$MYo2ZGsJApN<E~c2k-<S#f4b|Us_-m`ai<1w(eKa+=yyxJhHYb6mj6%qix`hNkfA3!OZkG1h$u&x^fx20C3lS$*V6sHsgD4JOq{Zm;93y}y$cj#vQGGE5fj`1HDCj_q8>JA6Djk6)pQT6kmfEE2hi+@z308Cb2_wVWW!tUo?T9m%n5C(=KQPrq+zO=L*tj3()3m%$DBR`b#tCpKngeuQTC}DSAvf7^#Fy+1M!7e_?JygPg*UvygPUWYA>5V>A%W67A@$&++uY=c2xs}~(x_Nna;=r9jtqGT0Efi~;3$9dZ;_L$W1IlGwB=$nBwV6RS&>GC>l3eF2_G&Pn#5mCEHyVRx=By6F;mng?`Bd9P-mM4g}-au&7<yhLpF0){4k9*UQNsyouTSd090$Xq&Rd|?tlh<F#Tz9>Ug)p2g62ftlo1^JWE2k@&W5)ZgeCA;Y51D^EZNJZG3VQ%_d0EUrmPSgSe!tLwwPcZ}!Zh@7<#BON#0^)MN!=$YU6cT3iB~Vj4!I4!oXY_IXk$9w!%5zWFsiC)4RHzkULY<LisAY)KNePAlTeHL_o$<RntVju#H5RTvgSOuZTuRU`zxJkV)266%9{xFc>$J!bipZU)%N&2GsqRg4zQ-`+nf0s10pQB5j-6QisD2E8N|K4~*1bFZKn9u-t&-22JdvzxCZIsk&=vDS5`B{uXMMhL*DvqciG6;m~j=$TMt1lAPN@w_3R-<1cpO|d3RQC=SBO;uh%aLVKK;GU#=Q5d>+^>di2IUX&i`P{IF`w2rv125dszU&e9_})HMGu|x&@2F+<+Uiw)IeL~_lt8LdG88JwZH}rxBzu}ITi2;-vlLvI1_^cyHe#WhJP@+udG`E=?$MKHt}Ty%_{gMFu|u@DOli%nZDdsyF*A)2os!#BQqecF<Yylju}|`_hIeV~EhB?N_wS4CMdW=aN+VzpqwQQML32$@1b9g2Ml4Sc_xoOTZNmF6u{>&4)LwFH?_+rYT`j#51o3?=Po%4*GXN&XOi6q-I_&y+I@Qz`sR@xfb58A}W`hwb4urereqv}1Ng4>4AUNSGFg_6Yln>vM;vFgcXPM6agvttDWWvaz-D-PEW%FcXHh^2R_<-=?6^QRH$hWe0)_|R0H65=6q2Y^o%iks*i7(ZJ&)R@SKt24yJB?Wf|Hf-n=;#W*##}NKKT9iE5J_?r^$W)^8z=sib%I)PE&-?aqVBG36ea8Z*NS>`sJGdTS4k?kDpfb!Su?o_d#nF}b0W-+>!u%|KKRS%SHmeJ$QIg;2LVkqq)7#+iH3!9eWPFnBOI3E!^HA`)u^f5L|CUAFlFzSF=yTQAB54siU=UNyB6?n3G}W7z8vjxpLJU@M<VMVEY=<G&Z0j@lrlcMh@PgGss7lt`FfD0I6>f7t6U@`L!)BLb0xQEN<M2uzcqvwFpfPbj6S>?Tp!Qb7sbA+vcJk@g<KOO*!oU)QbOIhf#%Aau?=3a6Nc^tZ+=Y&8kmIVqz9s!WX~BT^9TiR2JNagaf*bMK$%#xrfQ3&{I-;MNq+UVh&7<t6e1Lp-4tuJ!8~+RElSBELnHR7H5uQ6F}6lses-IR0JVV1_EAY;*>inCEoV2dWszNnk<h5c4`$5qw<;z11-gn3g#*;9g73nu;l_IbzQLN3N&&cBuANn{pxcU>q<b+nBmv%6DU?iYi7!@}D=HwNHN(Q2T4|>0=HE>cQyy@Hm%37`deWCc{~t@2j4zP7OgN^-oL2aHyM`5LEBA{m=IxZo7HiB8HYaV1o3AG33oGShWb7F42=n*NEK}YvpUVy0jap`IrB5Ziw=QnD>lmE3`TZZucS|<9eG9(Z=hIz&0MGivY#Ke8OekeMp8F*yzBE6?BISg{w#%<BD>R?b2PA(&MP_R}Z*#IumF`Pgu#jk|sg!<g1u~hk6l`=O_PbR~eKV6YWRP(6mtQ{8&Ga~%o>E!72cx^f?FKo%Na<E>e5V_DhHP0kW6n*^07_Tm_!bDXZW?@Cg(-h&xz}_XB)s$p^oFIGH<nX5wVElj`yg+uZ1kD^Q1`JWT_SXA80uNoYPTM2u`L<SK-ZA;6@Du^h{G)JAb$;YP_G@kvxZ5V*B@h7RrIKWsynp21Yu1VW6gC@_W8C;u9OglETN6%(y*5g5=LXPCg%0s3OH6Z>#+ieS;_-p&C+CTC{8u!g@3QS*@~W$l|e)X+2-{N$Z#y=v4nO{hZis<J?HiqmkHZiYPq>Zk!k9j4VURc`=gurgc{+Vn(|w>WtvLZEf^PijgrO$n;u)vywjF++>jPr?t;3MVxH@*V8q&~a_01pRU=WhHCFvTzyno@5#P(B!bokP$AyN*r+sn}E&Xg*b_5F{XLQPz1@H$QOHJwIJBPore1i>YA$)|lP4-1??MswPE`>mHnNeC12jTGAH?5Xsrg`yU6G+M>>PPm&Drz@|8!URsrp(~X%O}yV`)wek^Q#oteP<;mlL6*r#<+$YKVq7Xm*@H99tPisJs?+e&<XKqm9S(xCLVnw*~)CboWMH+Ev5BdIYqv`^QLJWICcO9bBGmZjzH!bnyj{~$XdHIpZ{o1+d+TB8T`b1vzCLA3C(yh3BdP;8d~v!w5(qChNi=|{2$M5v&f<NH(lgr^MB+b50GG=yRw~f%%N5?SS!^{C2FSIcj^yc^v-lNTqL+Js%6g=&?fxG+6Jy@YDd^tgtpQF%R+to7BodI@mqnv^(?AUtiR{J;hFMJK)WM3r2i<}O0C$2o&iDf*El=Wf@~OgGk#YnbT*&1qL(?E=0?Y4iyTo-dEhwn^I0+-Wqs87G!K$#gsd+tu0hsEGgEm9p)7L0w;XB^6jVA`)2V=bWhJBQGU@$fs#~(9Pfq`^wf9|_|E1rPij9g5t&pi*N6c@fAV&mO>q(T4q%cCP8W@2q-xd5-ZHG06{jE1Zxc4Pak-r%}kyUGXs};SSqC*F+Vrd+``Amk$!$^9zH6tp`(Cme*Ur5OOWzR41o=d#v67LQ9GGGAjX&K3Vf(_Xn@(xq-I=ME5;41l9trTuYhA~l4Hlm_M>Gm+<hjMw)Cqyz!Pqa<pJekxxY#k@B2pqd)a_#Btx^Hb8#yR@(xSN9qt6dZ-T@lQTWu{@$2Ih`bv%+C`woxT$4j;$tJAvR^V1JEVws-aTVJ#{>wSOBT2B27wBINY?Ds)Y&9EQgESu#Gk%8L0>Vnjurw)o5G96y~7((_p3-nZQ}EEixVoVz>Iu`fe2N1QCv<Wybnv4)nEo;FInlBA|B!j2f^r0C+b87%DwBx5^od)97P5i2KUFJQthf=FQX;4J%>X<>p~yqSA_%GNIm#Ps>(()8Sr!IJJqbJL<UL>K{}M;W#Em*xBX8@Y_W34}@O+rA|M7yDvjdzM&5h?1q(&t|U4r=Vb*gX$Ew-l=dAr4VX7?njYt0~#6dwouJ0%HnZDek;Nm71#wzgNIpvj{6DBb^V57wc!6p_#e!yvt91uNA0WHaK6Xkh;7b=gi<N;;-NcHwWKz<_ZFml1*a)46>uS%q)lHaV9XR6TE9ULO+{|VWvoFor@=k3+1!X1<4W~>plw#oW7FvP(1fO&_~bU-RxR7Ys}b~FlRFW3^C+_d2O1QQ3uIP-&nu``z<Tla`^DiUyshGJ5yqI<h@cU<uO{w0VII0F#>y(t3QYL@D(D*53cC5qgzglbd>hcEEe3;8*hk~j6@s_3hTF#fg(%nwi`>PF6*9LEIdnYPTy7^UcVk<xv%%^^V%;^oCdHSAH)lU5mnogbA;(8~2RzNMM65yKD5VaGU1ICt9Efcm-n(ku!3$;cXg0RI#=*+VO!IUK&?%#kIG-A2jD{Hdidp*n-524%ih@*bazVoUt*$?~+tK_Ie^E0fz{<W<xAIhL7t9vh0W#HI3G9VdHrT7gd7i8UV^uYV)&3ZK^>qLz75#I`7_VSN3W!!d`+8fU!%u@#>X&WgH8%xRo4n~wCc21ma~<i4q^3O|+Iy2h(r+6gc(Vg{uPl$L)jJ>FFDu}EeTN*;|1}_T6#bbzog+0d5y#FbqNG2|;ZZnI^BgHbzgS#Qb!g<sb&-_cUQMh|YpFpjxEtk$GG-eaRXQNkmgqu2PG=ZqRtMj<8bzl_`}&>RnUvMSE{IBom*{x>TKIqa?xplKxu&l^de*f@y_H(&N|;!gcJ$41<5KcVqACydSYm5fSGKF6uJK5ZFSdqi)$kIky7_H&vwAdU`^x`$&-^Hwaz1|k&I;pOaLgYebKyZ<5)w!|<B9|mNO7X6ksn3wmhYU{w4Qd%2uW+{#Y{IYLtkrtKy{V&5!SM_ZSUbcTcHCm@W@a3_~2p_>7wllcGvJE->}-cD-Hf(d3V}vC#pqS%zviN{(x+k(ZXF|Ji1#}^pM4Pe54}Bz`;{k2E31>EsUTLQ(O%{!i@V`#=3C=uN-8v{!<Fnt+I@pK~v7s!D%r{rm4y-o*(8{>Fj{=L-KioW((M&6`BPq9%dKW{FnEp7B3i>1>3kL!{=_dT@t(n%PeIXi_Q$QdBFovgZa+3Vs?)UP5EQ=nlO4QJSUV@qfre@uF?Hiz#zqjK6ffBFWt)C_+HYA!GOg#<)C1gr#B30TY(a@%_aM^8()iqYG2WZL3UB}q7O1$^Wa9=QX9^(J@Y{&1xaR;cl~)U;IWS$zAytF+yJl^bpU{SeqoCKB4MJ>?0PVD^ng_`VZ=o*u%XmAcuV$-?b*;tQE`3s<PY;b&r8qv-7u-@MNbonhUr0qUzkWVToT>WKN~KE?&+Uuf~>Q-=R8}b)LGnfo@FVQ!uPy4GPlQfW<I%M{zIB`T5+|a$kC(6f7Bd|_$B{s7*TC{^l!rmVbi03RdO0UeS7?;;fBEI8QxZo+g4BgvatWFi+p){^wckv;zmwiU?vSFxEFFzP#1?i-_%YL@m}Ow+}&~#{6s(*u5CcGa($EP1k1uLR;hw0UtM+i$?PK5sf3sURM*HaN3oe~Xhna}oy*KbR9zfP#CjbJFp4%;_%WLV%4dV?*vw+|ZY?BXNmWhVAy(B5Tr`@PR-fOLqC5b>#J&3bwqg<jFwEJ|BPp4d&?wCLQQwbBCMp2HnlbhLRoT=9AeeJ_PP-oeEz31TVF_OVwRhqY&XOxm%eW#w;dI|k<EU!Jjq`ndYoLQBTG>w))BV!Oh;GA%Q9}LPjQ)suBj-?V0!-GOVLl!Jt1wOBlq>FdITn!$A7y7}`9!v~Z{{NvR08_tOLx<8GTEO|-FNV_vWHGFOrqF=!E+L!N1JW>Ukns}2K?#s*({&c?{K#$a2OCfIH&Vyj3EqL(NQ`8fjeTL5g8UoAe{9_d0wPZ5@9Bjnf&~>MS_Au>rU(iE!+==OvG`uCN~?M#%9d%41q(M)}d$nkKiAD+no*Tia%|&xM<uAg#3HB-*v`zGD;Dta$J*Sh96PF1crbPYxHSGV-y(Be1tMkK1AnUX(o;1oiQ40b%HxiLPEi-iZO~N1~5!M6x}In<a8G8L+4uROb}jX_cmQA=^5~U`vDfQg^XdV7{e~LBXW*0rZ(^>`yZOJKH&3Sx1k?9_}Ko~;G)U({s+6HUC;;&X(#EEw|e^?x1q#;mj3tKd)Y&QCU3}l*~b2+r2=3L095+z;pQHT{&G+t(eJATVZ3a3&_84wsKAs%)D=PCFkY5cROvkZ?;khz)!17B6Z8<su2;zj_3-(-N@^kCnYjNghY7AHjkCtda+=2bkA7ESv-Xi<<J)>7FuZXle#Cq5y#-yZC;I1EBT=6PErL&bpY<Fv=uhb~%7@X1J8D>W8g~ST0>2dR0l$f>fWO2p-1!*eKKuanKkj3{>+(tBo*&F}%8n8^0!*cYefK1iXck<C8bo022@rb4!I~29U^@35NI1j1M@2Vaql!;z0P;mcfN2;#Gl;U6tIxIyqKGB?L=B0=-tFG4*A;P$@AA*ZhIn<iE?;zF=duc$*!PZmf`4}>HeK<r_8lktDTrm+Al)|`HX7RVdQ1xs*IaO~VoyF?ZER??>V1&h-Gt4xck6m*T<`OqLnI0yg;M}Re;;Z*@(YBjO5zBiApCjQr9bA^>;{*~&BJ|x0{CrxUf}12{JenQ!7%pwb!zu+cLN)M>0``pWY)}WWD8TrSO>u3V@&7;>?Rwg5f7HR5oK<SGX5N?ob0ebEpA$`TkCa$QicY0-e=oaYyX1^G3fpH*tozGM1>q|1b%%CZOYL3Ck}(~A#mZ)e|~OQa0K<fa40@M2aA3#Q^L>*yD!fQVo>Urjo)D5Up9@SM_?=j05uyM`<0AYd1ayY*ihTy5+j+U2N#=nU1j9i^?rr+>+gR@)!o^0ze34HWvpP4%&+aYZ#i?iripug)i44pI5Xi-P3L3ms@nFewV;3h`<*+E4ivd_sR6z7xO-Q1<)L0hXV-w6xJOH*{jrIQs{Qfd{@L}P|BSCX{HlYmmKAd?G*J5$-~Rk(_)*0gsWa3*r~(iTb)QD`ih>QV8NhpN<pB^vh%K-cq_YEV<jI`%X!RS)+k$r?reJnHP)42}D@Y>L`9P(N&;pPVrTiSjpO*wGzd0B~H%OIS67vFTD-BVkdT4X%Zx?f*a%)6|p1qo^Dk!c6+1AXxEF^13JIE?fi}1}E-z_^=5!vK8A7=v@D@hIiA!14REpR?sH}cCG4*NNonA_2j0IW<iB0|hld?eYhYkiy%2&0cOX=No`JNA+XTg;D$x|{E5m7#u{8P}y09l$KfnBOpq3HFEpV!*%5yoJBQyFi$jSWeHC{q+&ePAuohj@9d^_jt+m)TpFJ<mTsmHXi8rXze&?`C3N<nLX>NVPK~xab&1ddjdi76(&x6ohFl>ajT1%q6=MB=+%VF1Se5f1aw;UuDF(j*<_ScichUy2VC~(U;QSz?$N)MTA`QuEW61k^JM(%F$%T^aOB>a#^5E3poD;_YY_i2^LOp0ra#;e^ml#AY12WiNC{cGk=d~f;zEdVz|du4tL+3gr$qH(+G%Q*im}uFZRlb@AFq|C<AxneigAnAqv^dcZkda~^SXIOx4+PkVe%zbu(q>9QjBe^<u;RlE2kOTVmBPF2!@AyhF!m)-`W|*8AL^$P!yxm!Ip<2THCx~th`_-(NnIhnfRCKOS6_EWWJ^YVfG(vVqCN9@{Ycm+`6Aem4Ed5S?zWx7g**jE#sGKXIEMUP3p30udLf$g{^-HcAM+3buYfwzVcfCvWu=roTKmFJ+#pHM*m}Y_gm4=>Ddp5UG#SQDNC=W`D`9NpPXltG^%s1+LNoi`7S9iBi%D}_s87NcmQui2gx{_rn4gc13HI`_8d<tdBT$LQ;6PT9w#7L@;zQhyqo3cPI1(G1YTq5r;FhbGv?S|)K%4r&#xwf^xDdF;D1Jis`Zu8Rt{W!FM)1<cfq4xh5<Wp@dHvQ4<Lxa!3yv`SUwAOE3-TEopyA+NN3uJV3}O?Fuc>wF0cM+Ht&zng>G|)UkpUb@m{pKse<)!cC23XLC3n>g?};31YemeZtx<RZ@n6T7z>h;!vS8HLYdrR9jW5H0NI^_wZgA$^{b;_cEnqgDqZ;OD0blWVm!~#4>M^*XLcvZT(_bdicm9q2BaE)JdC#JhcA&)uH7?C@CWC`7W#X4%opT(0WZ7G%Pzj$bY5;Mn@8xS0!c6SqXhADH==C4$%ifa-J##RP~<K)fe)Q7ec22^;z;ZWsbfIeHXuE)AZ=Db>N2FR0cpp8)ZxwwNLy8qHW|{U0qMR8sbfOgHX(gBmjd2=1Q)|Q*y7WajVOot<?<*288)F;4Oj@6G;Wy8>{T)piNo({Ut9Ln5CAL&eWFX(5gv$E2ypKfs}3<jD}5-NL@kNzB;_^K1!*4)^)v60I<$!?K2jXZUFeiifTq2v;-AvHEvm%g;*jhb-Kwh)dzj~+p3Hy!aavE8X(Q^BOM%2A1!5-YgI?q4nh}(PA6kJjT<QWHS)gMUxX}f=vOxEvoea*7`#J=!d$@%EZtS41Lkjph9PeSP^4E>{rER4b(_dJn(}17v_0L~<j<xWo0%&1Fm^1Rhg9n;8a9yk*>MA9X5vaOA{0uQwJeFx<ckt(XLm!0*60gyMcX-W(jS`f<kzb=7uK@RpC(jxvDgZ?Vpr~+AR1k^^Kuobzziz}YQ?^}T#|vy}hz9Njc5t{fn_OVW`8_72D6XljRRTNC@0VDDpj}(d@UF2>6lcE_*L(a#%eh#JCnSm3zIf~qwQAO>IbMY5fw2@%9eTPEPu-73BeZiCvJu*O3)#p6YGk1r+2lqRRwE0mkwvf(?i~!Co_6?Yxo2$dCg9H8wnM9pq1DDP*ameDRwF;%x1N|j=*Pf88zchgEu4*svzsLs_4Dz;99Gt4aXiBu%J|2os+W{26HB#N?QuLx2I-6|wtjkkbn^U{)8m&<o;^PjJ?Ae46+6xsvwm8?EJPDl5z!R^@Uk$qG+YAs7ye2HM`$HNp!nm#+t=@29X>xjK6!HT<8f>s@*pa-QnE~`{d64BuU<{oRA66ChWTNBj%~+|fsocsnU{0JN^HD1dh)~T=Wk9{;$v7yT$kfxxE?-+x5med)%X~$i;pP_2qs44%Cd%*%;!meBu0jna6POlF|<p7K=Mff#{xn0hyofv42r)WzIyYQmFPKyW&#KjfF*{g1FLW(USrw7MkH*#R^rrgI_G61d*%!AJqyuXt*#~a*+q2$5Xh?wpd?;h0!8rZ5+Hhq3zVs%@qUH`Qz=0^5=cLpTqd~f26=x$<~%SP&&Ooh^K|)YP_Lbjn_Q@7E(uW&&PwqU>mB41v{#fGU~zJhsO%N0*RImD^Klne!S7K5M;Qq02^wwB7Qi_r<LM~ru_WDyC=)e*iar~?I3MeEX2{=IZZD)itnA5`b|eal{$>}?$Ar}Dc{(XzPU^L{&yP=2#_=f$si%u<GOyVg5_sb|xRj>`F6_-V3R-{t(<N~8IMw(pQU<|do2C7XUXQZ#(G=~_6QwlECedZu-;9z|SoZ!)Sn9@0stIpleFxs+q7J;ql`LN`CK-s37sRzhi_?qCsUh`no0n!sjJHNl@GV2XG`nKHHv3|}FBY?5(oc_!K3(RNYc`wIO<f~(14S>hI}!JTUK{<1xF7V|=uag2!BC72MRrH%yNM-Sou|^41(_&B6gq#U{jEB6C=|WzuhzO4exr498Cn;Y!F6#NTo;$&brGBjxjd+m#VN39C122x^B^DRvy$)ZRU0h9%`X7qi}Mj$y_OZYK(ptuG_v-;kAUW0B-66b*C4`TsJXK5{c$#3_5G)0T=sdI6h&3_F<#1@jDWB>dua=Q2+YVGfJhU=p)YlYLP4C2ErG>~WSBlduT6MBLxnC1;P)vG%htA`S679f>cX8}EVe6x{kw(HSu2u-VR@4(ZHKC~y~5~)6=}#1s92Y(barCf)fI+;4s2U^U#C=K8HUt=p)|OYAfV$dHkG|cMU5zlCGd6v@Bk2wqrs(`qEQUp)(%7Al#K=yu8!l=Kz10&0}F^WZJA|r&(A+h(|A^KVR4QGFGZ$al_axoqep;VYSBY{X9uql3neQkIjT|rAz*Ghrl@B~L0Txqszr@%a&`5DDH*BEP3(qmBESzhh`Sx53BL4`*`O?7l2N&X3)88sae$hsrYL)l%Z6bJ{-GRA_Rt;FJz{kH?sQS&=AnrjZ)ipW$9wmp<0+7Bz#3h4bb1lpa7Wt2Ao{gQ_xI7klV{NZ#sz4~yO4uq>dd#%!O(nn!t*`Cm|CbpfCVPTaE(D2c{Hdc>$Wy+MDngprcc}*&a|W34wg2EN1L|z1EM#(q0$GWlEy8B%}_)|*p1v(99?&t%s_THt9z$whsY8%k=xs<BeaG=#RYy4zymZS={QlYBxkn9ly!Sn^ieY^sf<LbgOFlO(()-QnI0SkTU5x&Sz4VHr9^~3jyuQ-T%6Dud4)UsK<@M8oa|K6X`QpS4AJ>RuYsny1^~%hu|H8G7`&dV0JZPz#tn63w2fKs!h7yD#r_KQka%<&RA-k))ujZ<*zdbsw`$f!*95D-?gZ1Q-k=6s`ft^VL9)We!+_6{{-+nf@jyx7=1*VDV7tOIbjqf}vRq6+n{W1<rhc-TA~s1P-aRG{J9f7asZE&bE+sM9!K5Xv?VZ@G*7d9L>@;y7iSyg5wHd0_-sZXEL^H7!0-4v;aM<BU3-v)hufJ(PuVX)4vMk$m%62QtZaQT*RatX)s+;4JSu!cc3)HAbe5rho6GDm`<cO6f&VIB>L}))w1{h%xwc(;8KgEHiJDjD(B*lG!p|AK{Vx|P@8{7!mQgi~u_2spN{zJSV`YF&3UYq<PS}~CG@>(FL5p5&4LVIj$+d!3Q=Nfj15B2&9Zkavrd^6=7b;j7Q1IG-_3x^{TF>TOOP2{*_N9qQ}_Ln(6kgB9b)Wm=$zy+U=^D9auiH70#`Z-Y8?=A4OA+v%E!_a~~6%+KPCGIPBcK56bG<0fSMDDaIKeo@btxZA4;H0oVY%`x~pFMIRX_j3sCEea#Bx$=&pRSpV8l@uGa9d3HwzrA!;pW=l(~lp!u?2(vw_*2km*~RQ4z7W^T$W67@hX7U55=o>hQVvV#|_>NcDWb3c#pvli3y}kN*glym;7RJV4Cl8R?~jTy1^W76l@@ZT?<<nQ$@hS07ki(M&rdrHpv%7)L$l(=6OCI(6JE0s~})qW;}>Z*=3yIMCx7>l4FTP6mYN*p{WEv6q?S(M_|z2&?v|Pdu_sqii`ZyGD^{cVLZ5p1A>K*gzPGV!M_j_hr>VDnb?fwOohdA4z9n)iuvNzOE}o>s%33c_xoFcWi3=70^s^BcDsDa$d%Z$g~;t~-cE6FN9bmFN3?lIbnP9{UA-f)ZJK?-e0n?L{%+-VTD=fDV)+{j!P;ZpU0WP+2(0E61WY0n_jg=EECn7!bGzeinrqFET@(LflLMNB?pEATa?@R+MrGR{PZfUP)Mywrg)5c@xb^sNI{3IV#>ppME7(FP*p6?*jL+fV0Qo9<J5Bz!NTYX8kD7<sJdN0Eo(_4FBCsZOe3lN-y}(@0uv#ru6D-nzYD$uKp<oHI2@1NUgdu&J8I-hI0{zmnRyB^(&kqe-uOd#Zt=LoC7+q4_tt|{!jn->W1V_Ek3vM^|v`WTIGTSjumg!8y6UFZGZfbX=Fe4NT@U#gsO=tUo0ZjA*c8r4Jvf3{@)jXBps7Bc&qj-EgrUyH;Vz<aPLMs~mda%no0Zy!=I57n|rkG*Z>Nr9r8ncLY15OJ-S~Ew)0}jXG+kr_!&ni<OL(z?OX+k(xD`J!0Z{8P6p+QY}Bb$+KMf0)7=zdaz+iZ22%j|Ytyd!2#GP_Sq0pxno`dLpkDCmfs-l#4IxIqNlIs`V=Az+^gn*p*O3BpVrW4hi6mlC+*LyGmCyL1)+UW}oxBFu6mq|?CPE@5s9ZqgylB|Aof!)akcDu5aUR_=RCy7P!LS6g)jaakO~+Wp2?Q{^{EVV&o<xJmiCVHj5v*yFx=HUxC?Rf91m!T}V<KVAWKxZ~^eG?~w5*%`2y0la(Pj2j^REpS2Te>Crd{IBa>7hWc_B?@@{9hLLN=%)M<xUF(OnO$_h{Rg{3yv6$Y=bDuNyiEK9FB8|iGBmHt%!@8dr_aaO*47#qWUKB5ZSW<xf}j5<z9b7=i+NXJYhHeR{>rN&QgJ8e7Uv-6<i3z7gj8KEysdxz5pI$fz^>Ww?wU=mq1qS5Ii@;aEAGEQZ@;cmxm;arE1Dh6ap>lZg#X*<YAvq!u_e1P&)aR=WwgF%r&M1g7=T-Lh1H8&%)V1rc3ZtDu7S3;OVo=&9$cWr9G6mp>_t+=!P<?ksok)28llzLr`x65tUe_zI~oKSctBf#gI-@n@%7h5`mSZ=6%Gs3Ysu3fSp~#mB{;HC#a)_k2R?Ghmh49&9tnO@0j@N)*o?FB+?61}p#X+IZ8gO@;#X)5Fr@XQr*Fi)uPHUH%QRNVNw?^5m0;v`%fzBA>vY3#uk>v18`?7Sv0*dW(?XI}VrZ05Y_N=vqTMxDH6sPbo}Nvo8C^o5FE)mweK5mD%rb6|?+{vDKH%h8S;2DKJRds-$6UsA)C?36mev#x<7qlj!AWK9Y%-8`$<Hs-$-Jnub#Ck%GKZju6H=VUWQ?pj6k9Y_hL$oT?(9~DfWHogfInNV4ImstesnD~b9bRL)`zA3V7U!(ta*yF|E(kEW1xPS?$Pv(nx`0D1CaG7+U&LwDvX<dKaMsjq>AD7r90?_=6Py_ID%b0x^BQYz0{w7!*DiO^e+AJf-@k>ngoRIfa_HD9(9whTHx;<6nZG2ur3(iZ0w6dZZv_yOwm&OZ8oplVVJN_%?KTeu3bAouKI{bA|sHq$6aHlI?nOZWElrN%8VD~@eh{kjBn|UZ&^LQUsjF}U8I(w@%<7Q9}Vu8MzmDpb6)si`$TM|$@y_gHb?in-qaTCWK{rPCkw(;FdSjqN;Fo)bjK^IxMe$5*?K`?Bf>R|A)4$NFGrOGEI|&$e2Lc#^pdP$t7>*aH3g&8Esu_2q8=6UO@h&kwnURr;AI?idMMpTK#PLAXmnk@hn!VETAE9Kw7m6tA1%YH9o|>2brVHMT690mrz*@UP*k5r!pOBBRk1*+a3Ni$87|Zelv0qtbJm2l7IvwiwG!M{aUiKqVh4be?$!iapXFw71*joHG{N+2N>{NKp4sAnho>h;M^E0LKK=2<i|0oT%?-r5I6Y%rE5A6jfG%Jy^cj0~aQf`%$<Kj<e=&s)4>W%Q5aCZlhh1sNs45K|G^N2YQ5qcaq#@&(G|+bF>c=8ESJ7)%4T)N7X>onUn2cWOrj#SpI!$R!!-}TVsK2lwebKz4Ap@&l*c1h!Sr30aZC}_9#jshc9kDJ}xAXk)IXRsM+rvmW+VLEoFxrU88VRl+SSUBdC~hh^XLq)@Hw`;?uh-$`1Iu|&dkBh<Cs6yxH^;Ajc=P<(>8m#<B_45WwI`zhb#|C+i1y?4J8=B+?a@iVd-Hb=$KQ+Wz}Jmv4lsHO*yj*k7@&u+l4^c<_hV2Z@Z_G5WYCBDDJopbL-$$Ek5n3<^DifAH?iEtq*jH`ag{+<tm2eX-M9qMgDS?Q65Vj0G$pd%OR{0V)qC85Li^Ev$9u<qCs(9iSI^$RdGcD2_3w=HtOOf4SP}0!R7@->Dm53IEObtwEPImUS~ySh&~h*&?9f6`>sf_n%nFt7U~&!ukTbNX=Nw^{EQQ*P*Ok*~^hY5tG<)a%)SZXs?cANTb9cth{pnJpHYdsosw4+uPLUa3Nqy(Z(Js2sn45=%a*hPv%k6{7x1flt;BdvuVp@$^Uqzz%FRS@?F0P&LZ)~(XU*Ebj;6gVi!})e(&Px<TivDU(lEEK_V}CJv%=wDKVZcPexjMR>Gom82m|`-6#CW}<TdSGYJGl`_cHDRG5OU*+c~u<7)`{K<oz*I_C!}F51lwsl&yVx|yPRWIpocdX#gM27r!G~Kji^R?)S8>w<PDhwtgZ_jp;z}U*$u3&3rwC@_Z=G-tkG#G=+zdc2dir%(W%7-EfDB>WF3yT<-e&0CokgQmfQuAB7#~lOI{jf-sPk)6Qvr_CP^PJ4&OdGX-E%$RPTF!_+qZUq~qqjVRgsf*d<Fk4yA6_aa<^0(s9!awYuYP?UE%Ohf)+9bnTAQD*d9hqJ@o>i^VBgwpyUr?K&@=6>i;mLxNe=`6H)jN$0WHnw|eL;pelCtoZuL$@8OEPYzGt9X&sOesZj0EDC>x(;^#x>P5iy<8>qlPwZ;z-<?g&XHFNF^o{LN*<zr({Sl?M#W{s$L{9-Suc0`N?dY=z%9sLj`uTjG^zhMW=Kce+H{sj6UAq~!DcKZ_na!Z(fNG}QmCamWy0lZMo?K-8p4rTU4&4v)RpEWR8NNDXV}$!wGdnxMX8QSbn$AwoX8GhMwVDyW_uTJ}-OMJN?}{sV3u$IE_f<1!cF@xrOml9w^p)rRt}{1A7q+`*GaVCYoo(5SxVY{Gn%Oqv3E0he-&8YbbfA&8O-tB`yom=CML9eeXVV|~=CQDZL_4<nKF3x!g31j2@aRsI_1~k5e316o;NnvBCi?6q8XC@j4F!7#dBS_A!|9XLvXkHl^A9LUQ_2*mQ<_zUbB{K-8%|Uu+5fKUKeh1LC29gw=vscTz_hujqFoaWQWnB|CFTX1HHfoxJYJs4e04CGhCN7JE)}0AY5$Y?nQaAj&<m)uYp0{Yi~IL%x_})5oUtX1OcdaaRHD$%FCvHBQA1|HpF@|Iz&g)J8T0}}XVuFjQ@Ufu2YKNfR#u3ZO?cx<zpbxD@w18KPD6$~;$$j6X9M7Tp^cp_`)(2{zO1S!azjJStzEn3U^+AJ`L5s$$*)?2^b(g~cAbuokUgZpijAmiRlRarH0}jxAa@bCo%m!_S>>f&g$z7+6jwBG%%5<@svCOCdxu_+3<=Y$Vr0^=D?t@Y3c^EJhS}m^=vR%%P_k0^sMksHsg4n(^m{(!@xXod{N2gR)05}NCq}KTke?5JJUl#o@#Nrn@axmV=Wm{w3^%XjIr-WVZ6lk`n#Gg!$7#Z5LUri`x~rltXnPf3Z)jC)KOj2Yq2sT!xocJZ&a6ShczgKvNU#&9PhXuxe~;AI_1oCer1bORot${QSmPkhEeh6bEf2J?+mAk|38P{ht(jv(idQnKGn#TC?7JT9WpWiaf^a&k;ov>rN;usx92Wo&k|5Yu_0w7Yn}`Q$#`N9XB}(?}`48QrC(mFN0tEx^n|zbDx?XY*T(bg-8^G4=tyKq&g!b*o(%6{>0dr;!s3HdTBSAcPAn!RTBZ)>Hs3_goSP%bc;N<oq?ix^s9{o$dU()ZF4b@stw<}Xv-$QfP=-Di}5^jL^*m?0C8&X7gnTq**q8Hf=`dz=8W%IP)pl{Jx3Y|?whyb)l{XSOv%(^*y<S_k<LfHx_qHb{Q!XOH!e3o5r4KM2~SPSGR$y!zg$(k&*YO!MD;mJ)&vY5XeK84;4@RazzUXjL&6m2D+nc&A}I6DKf?QkQ<u{B(00A$Kli?x@nU{{6jl)kgou7)dV*;n;qljB>kgK^h!LG&E6zoH?-*Kvo#V{DaJPJrl!#$go-CZi2Y!F20;+EtRK=*JqurYN~mMZrfG>_lp#z%CxXdh`643Ypu<zRQLk+!Z?*lR}`gcYPx|CUGH-P-&;{-n6o^Vn<4z>kD?Iq3f#Jks9FUdZ2*1At?BxT{|TMJ^xF(RLs9J7k?bp@OKTw1^xmB(^;lnKU8%*KpheN14I3YERp-IWs2=zJRoIxjKhM~h?D<v{1}GK5+J_{fb0y{fv6mLBs_ZY#o(mdkAz0gUkpu%%?Paiy)*HOcFPH8%BZTq%IHuEG}9>iwjGeIVGq28_x0eVUra65XLkz)tFM9xBCG}Q@+)RQI-k@W>-O8i(GFD_mEL*g;8ZjfzLGGnGF4H1R?2BIk4O>u2#3V+u9`sefl>|xV}poixBduyE(**gKZ%Cu=E5&T3|tgq_Bs8lc`9l_M#>__M{4N>h{X8)_~_vD$>F<~Pw1R@`{w!S>sN1nJU&(L?YdfW;zswvt(x+YS)#ufk1<XGmU(gX_RWa{9S#%`^O%mJ6Ci?bemKPANFO5&ec#FFSXl#4pB((<Tf;Ar0d3RG(8apEOAYC{^argiddSKx+rjF~_lp}cFT9X_6OBE){R#wzM%@Tm517n{<sx4un3oIKC2V0J&IsaREnv6lhN}hmHmeMKPf;Z?gyc(%pqPduOeWLl$c&ZppKI^S*B&7KWe%*z+zJVKoL*#23QRXmW*Ef6j2$WCMPigl9W>IK4KsJ2sUszifm5RKG!1;Se~S8MoDj2G;Le|?(<t<P{gzX!&7IvzE<ZTF?&w%?czoRg>#n!JTr-witS^5S8UY&)dv#S)l2ugbb12~<tkTUEkTgUGtkIvdSvo`&O@y{D<7DY59Iw=OSP8Z*h9C*wXN9yCSqP0#J^uI8np7;nFJF9?lE9?X>uL+Wv-hyUb(7O8-?dZ~da%1rq4pYux?L)?>6xbg;i?MHI_RHFS79x0t3r5>=^eGziVk7jqavgEDC$1r(9I&~sMuIh{ZE(EW}jb*G#s(GgTfmnQCyU+$A4%(&Zku!{_DlXUv;nl>UaCEe?%rub-{+ZXCNq)4f-TM?$6S6Qop)}`B}n$Hx1SvYi+TU1O;7Vpaka=yh8sMe4-qES4;84IR&q7#AC<Kxz=9_5FHD|wguvW17gz#aU(!<Ef6~v2+ks?L2TI|t^|lp3&edJM8^iP{n5B8yP|8|R;M(J_+&tVWc%nm)W34R;H_$ZX?$_A>|FPvIsv$=!;|4fElrFlvm_V(?WoBB?;2%Zs$@Ka{;xem7`9ZF`Ubb`K{9|{n_s<5lR>?Yxwz)p^cVW~J&3Z|>=*hMegl!W7sZ79rSPLQNStS^=U!q$eU6^HCBDqBTW9HcHhGuKM=E_eyu8RS)04ce`(b=TGAX{n_^}y)iI6w2J9qIq5o_?b_xc;U@?EV1r&$4~>BH%db2x{c0SvS8xE`0{`&qsKx<^=Nj9+&e(Gvc<?!sUAPec+MBn3zqHqI$I`*jzcFFV!+Gh%&-@0a#_4zFS)^1}?{gQao#E25xm>3}kOZrZ*9u4OFerRy6k178vx+F?2|ue|TKwj11=yE4>>!dH<XccbxF%xC$h^mx7`J4(X?ULv>T6He;S;zGL9+SxY7C{Rhz(>We&&)`-4!xkKFALI2FBu|sSh<Mt({#zq5+m!8vx1U@L%>{bAEtU<1&gyDn?O?4yCG5luq^NwBR;<i-xNr$vAO8a|nEt5|o#nHE&?uW{L?fDxlYTmQnqQ~twktHD!<?*)Yxmo25OZ3))9dKYK~nUSL6$@Zz(d_>z#mM5mH@YL=Qusj)9A-n@b)5~<RIhqQ_C-VnhcP{-nTr@^J_HD=vsy>b0j=8g=tbOX6XrLv!V=KY`Ne7K(i32vcV19jk-pXPs=kN1MsV*O=cKPuHTICQ~z2%GjTRtpe+CRtt}hOORn~kvYX%p$Y%vc@<u;^Ff>ld@e#z^G46yhhm=S#NCaJz7kM;=2`!>Y3gyU2Z46>@n)F9eJ|BsY?YKRNZ);@*^N8l8#=e&<sYb~wnSN24WBg@1C1c4^Hg_|A8E`%^kWT=?Xi*rR!+RT^nk5W@qKkj{^l{HCBSwl#<Qkx#Q5uf37EbII3Rm=qvxCo%@Ovo?Jg=7oV@WVZn0y#vEE&d2dPW#aH-3)l1(cT1+z`XK8tO~5m^;Jl5Ra=?gV}{G3~6I6qqEl1DDK1{=84c*-@Gg?cHAZ?9!F=hH2LISyqXh5?zX=p$AZqpJ@hBO>JeTW(Wu8=`5f}JMN_El3X+R`Kwpb|$YcvI(~p36W%Y@qS;ob-RjSUe&D;;{L?fDoO>~$h25MMlIqsQLel1a(ou4K3?lusBE?$v$IqK7ctr#yJ`D<sJ-H}C*uXbDuu??Z)Y^&^iG>CKP2)gYc{?ys(B;77``A@^m;r-#6(MP167(yKTh7|oG8w|#&GYCax8?@Dsm^So=F*)0k!^w1h#PucjD^*3h*mJ>^niRSMpp)Bie6TXTqbI02X&xmA&h#jrg2^6@hUb*#I#9Y^>kjM&Fe7Im#bH0WAS)otXx6X`3Rpa<Dv#CA7JcfW383uDdPa~XuwI5>{ULUd(=RZLoPL32q#TMij+_eXNcqJukepf;l6F<BxaWOShLTg;QZmRFL$$OHJ#0`nO(`TzW<>nhsL~MQ4P(devqJ2KLTVJ*|JSp*=B3QD>X2D`o4T&K2CmNsA#-luLQbt76@E*|k>r6j03!7hFc6Y0Feg)=MSh5$tYF7v)rWOe@Ma4)uO?(MNVz)%yvI=;I>od0y3(8+k7%Q)mt4I_E~euY@bW}#kh*No-2TP*_7ed7;lU^e!88(VFA}pT!QsQ?PgA@Sp?FF2To^F2h2so0Q^1~KcHjje7>N88-f#aT`ONq91pp<qf`o}5vU8%TCzErYRAJW%WSTY^1)2d$y;tQ~ur%hyG%vU8ldOi&`X9&pOOu8N<fe#bw4;)74kh4-!#-2KH*xL6<NDrnCQl~kM{+Obc!g2dEj1zzmSa&9sBoALgXQ(8gEfDX4N)OtUFvn!{ykX*FgAhX<G(}`OT7L~wCYr*x8b^4`k>@9$D@n@DA$SGPX~U`bYI$$hF-SRZCc07S7`Udj=rSMgJRs8y<N;dFup#DY&(rWBWS)7;x(sG{Sap;r2drdyRsF;;72Pq5n~lSLtrQ4E#TYX5M=pZ8kJQkf|0Ij4ArQ2Lw)h|uBLyv9>USOLr{n^$3QRF7=&F}j6zlZqG4F}>Eq|u^A*fzyM6z`&KWbGok9BGY{wG(0mjRGB?mhI5bd_$V28=sR@((a`O8-IWOs9S$Ut_shQmSP0-<b9E1>juHiw=2vMcx7Tbng4#H;&4X*n=TF_Rie?M!zwJ`gaj!blq$%<~Jr>|VkQKs_Uz3ZGJLAb^{bYZd_OH6Y@rH>XssrmvgfSfS&zUi<y#bFHCHzScZ{0c_Zy-id>Sr~Nq=x1#Q;lTb%a^VLhtpb<BZ`IE4N4Y5MXHB9ay*J+8=PtSx`le%oFr!to~1*U}K>I_71k^kzRIJ}}?8GYJJov8&-G1_x37STEE9rEou`w)LvLa&L)V0Dtixu{?2NR&DXm2x<~5?v@jF~6UW^Rr}Zq|n+nzuF>X*8*&+BsUE;Xo*yAsX}?AFp*-&@t&y=RbLq~rar=faU@|Jg<u>>7)KrqTgB?JM)tb%6z+BhWe;RydLi1@5W;%~Y9wbAVp{GecvXvyU2%zf0%+p^z`jnCiMfkPw*-f_l(<8&nL8D$PmIkC?qrOrMwm9)o!jr8ZcF46e2Q)xXl4UT%-czSM#BaomnWmF|B3SXh;Js7+R7$m8$~qH-8gVWuR4SI6nZuJl0&$p?&?!`<pJj1<HJaf)*i{1oW*6e*Eo#V8;xNEOVfhH4hCf^CQEk>lyAwuOZs~xo{#WZ9L|l%v8WMFiSWtYI3o&x5!yMgCS@C^V(U=<aOY6RV*A5Vepn*@&~aY%$mn|Y<}obO1Okr&r$vaAmk@K@SauQTddn|hlJu_B3RX~Uo90?m7W<HcbU84Fx?>o5Kxrgx=@NcLAT@p}P@v=-rGG}xE19cNgsm@1hu3NCe9iEHLhd++iv4{f+9`qKpdbLrE#booAWHBNDPLa+7*Mslvll4y-e4BcM|-aVQQg}iN^gv#@L8iUBo{$=t<X>!+}qOOn{WLyS~1iYT32H_+PRpydYw(4;bOCtGC(u%1Mu1Xix#dfczAu`*G;ZV>L%Al-Q?P@JIOD8W{uQkR^YZYi=b?cHHn<q@q$TRln9L*YQ`5cibGvjooT8u#S{?*gXbezA;OPoE6Pi@ckLS`)dz#f;=9us93Cda@9^<NcX5P4hTka+k~tQaU0JJ2a?MqEAYr;5Nbg!U9{<pAJ0Hp%;T;^j6E~vmEwP62YOSGLZAcQl&cWaruRYD@AgM(xCVJdcRL6K1?Won_%+0^X<`o&<u^jSpn<axR`_TTV*&7V)VQC0njAzi;3dTghybWh%S6R(a2`ChrV;#)~^c&L>|1<QP=RiZO9)p$`1?rIt;L+IX+BF0^S|4RXn{mRgA(e4w=vWdzm$3_3l!Knia`<yuB3+frlG|U<Ej&i8uDPA!QX5XGFhm-FhA0LR9Hxf2&QLjR$M{g5(njxH!JkXLSBVMKAn4>&?O`w1l*+3y>9lffv|^s!!A^u0f*55(4&)0&Y>5b1!!Dtwmp-Ldn{6$zSWZMU!mQV#pADnIhT21GioRh}C_KSu$?zSruXMAZ%vOvG<-aYU-Vxm^TLEfxMf<YX0;tU|1fVCA?1GHHIpU3K$4I;u?vbssPZsn1c$!Tt0mQg}AwHqKYo>#<#^Ks{_@Q_N`T}-i!)(sC%_sR!oJ`|)Ck{<G43ll5cu|B|zZQN9#`P(^tUn(+m-OPQM&9EI2y{{5-%#Vl#^X>hpnJjMy~wh)93|tSx+sI4{Xj<;af=yVW8(57nI{uYLV-U_P_aD6#Qn&2Lk!0W`U6#7<d;@D5d%uYX;;(*PUT5-hIdG~#)|1E1@06>TSRCxwv^X{aD1Y4oK5=U1(obC3gm6z+y;Ra^{bPCgf~k8N5hCTuvGReUFIkXj#A{(GE{gM*?5#M(mBj{1UvdNjmXH4jKi?p%O9V$Om+xZphe->vBKK;fYICNM@RnXevHkFMk_uGUK5J|6Y$T7%YC#8su(k-oxpw03BsMYr<n?Ya%`~E>TJi>?l!lVA3iml)JN<dq(wjo&(FPm&-Ql{ay#)p;5GX%I`FJ~^`2jSXGCX81_NsN5JsDVTn_Y_txsShEr3L8QiN9t5oXd!vHY`im@LNgI_A2HSAm?eBgr7Yns^{JwU>i5jnni9>uKw30bKNiFAz~~vfgz0O@YkZUs8RtOH@dL@{9T5z476_6SoSuNZ|l;kW5ijd)$IPh@re17^HBm!Q;7IHh9vUN({tK!aKv-Ta5v43~*ddnWZ@#QRe-ZAi~sa@eKG`X5hmyTA}DWej_Rqo->^-S8%55_+L~?6DRCbu=M*t94n`=8?~xQR_b?UYj;&o%j$HTI`7x0gVCtS=G`yq39rTxEZd=Tc-sR`!K+My)9g^#NJYo_(JH;cy+DZfx8uMW9ysDZ+xM~X?HQ~-q$4Z#rp0)OB@a|Sg%f|B&9b-FR#{A8qliAm>s9IFx*J>7s_R{iQYs%DaDd9$JZ{pT=gM3yy`I8Y2kCg8yq8PAqid9(CYZU`oZH=PI$iwT#O=j~p-*T|8$h4Y`Z~KzdpuEVP^ZD!7<PUC6QaWA;7r+8*x(+eMRt?EJuA`~nvtWKTMhVybO<uUpys7C%S9F)yIPRDEoDVn4(L8RSU}z9gADLs@TnRjc`Il5W>!4j1%H&2-!9&oiEIbJwsfCG$BLJUsJ{_+7=8Tu`20t@_u(1OJ^9NdpTDB>qDf3C+25ntx&6Tj{wh%XI+;%K0^epswCh$lJm#itEjMxtYO~L-?UgZ22B_QG>|!>X0bZ!#bqxGG(LbM}@}q0p`{i>hZYRbn2I9)#=+9B?R(R=F7;(uH{`1r}ZB21zN$5wA8=^^*ofL)u7aXeZ*>ZvbjzxI9!|VbW=enH_F&(@FE>UR+pek<rr|ICA_ipG{v#Vl-KiJlO#}X7Wo9!KCf>RkGmMx~b;lfV1*s8K_>{zF4rvv@;^?S%4|4jZG5{+9sD&?i+_ITBct|YKgFB&xzCpb9l(Z9x<BYJaWyg8vaC&rtn^yaC0gFWc+AM@Qyey7|f#R}-jAM!m;PmlgpD#nxi7rKq@8K()}e9NK9#k2vhL1@6bC@2t4_GHLshJ%{PRbZOcU~Vu4$4UO)1amVn;Lw`ikb!*h(_J3A0p$85KQaMa8})TgPwV)i^_*N26*+1|^*XA_M4vIAAoUa5qK?N#W6P8LSM0Re;4;*pZ4%fKX}b|2OR<-+AsS1plJExn0bsuxl=~$}tRT2L8jGo;vC!s`Qw+Fp%3|-S5PJ<hjX-isd^sf!rGWlVjgxPR!DR;5_5mpT9N;}Ab87HZ!n&N3bUUM8DBgYov9TA`xC=EMK>Ks-Cq|mRfeovO&eYq#mXn2y1S>kxR$XARx2K@^0j5Qt&L}>Lnpy#<qsJmBlhFUnQ0rww_Cs4s(D=oN-8EoeCBWE}!{*N+*!0DRy=fo-WBdXv!l$Z-*z~JyscId8H+}HX3z`!+R9fR~dO92@vlOFnE2!|cCMNM?*h91X>~%KDo+g9yw9-oxvne04rO0ZZ%$;^SdeGWh-zBq1CTL4N%Z9ZtcD1~cj+PyZF*qZQ__mjknEffQ{F9i{4YQl%$ol#R_?4Xjvd_>@><a$FV8JWA%Ixx$K4oIM3?H&>;XWpP$hxKv8TyZ*Kg@lOMZLZcS!bmWS(OuWNss@8?qc0O+qkCbaBG-+g~QkxUTTn!SG9{+Xm?oRg5&75N^xwm>W+h#;oWr$*RC)1>-q|pC^&7HFAcNxUL1@PPbdJ>x(c~Z^+(l}Mr%Zt@0Wy@@0Z7x@0SLb?|(y|DH=8Z8O4q-(V=Ls#M0Zu(fKSJz&;9WYRnQssqQ;nQbBiij6Ln``1bwSf{X4gVYmo!^FD&z6k(Y)Sp0?=S2{Z!zPW7!<vs3!McelW_k|UHyL~oHwykPp%XM5*x4*N!+1Zj7?+;Sf_&&MJ=F1nb>DL-fd#8Lf_{|D3l8nb|1McpY1KxDdL@T@;a<_wE+xIypQmeb|&T9t+&+Q%AtaWN$&wUhbCp$a$h10<9&I6#YhSLDWUnisX5?U@+V96Q4uay&i#!mPd2DRCOzoyf@Fk7c6_Q2T+0U`rtdy6@Gcu5k(+V|H2&S4`8+9fdIY0Bn~++rnn^*66CY;UOY)Gr-?&I7Ojn<pF3i1k%)N)KAwz$HmeD8L9g2b%DTfbId4x5XaNo1Pi=0SQY{vAh8Obhf08zGh?;K@&>Cj6jQ9>xMQ#j7yPM&9)!u#49$^v-Pwx0E%lka1XE1u2H8U@72y1*&wBbU7<eFo?$%2tayQ;4Nk9xqDf`FF}^LuH{)QEkRS5uX1Us4`DfSCO%F>bfnQdQZ{xUOQUl7gMRZ0HgTVB4Z|RaDdh1P}HGx*4z~rrE`C+f$=a<QN0SJ%Y9lU(?&bZl){v4&(AZ$m|(XyaBaU{_9h?quaAbv;nCx<^jd4C)gqx@>}eY{c*m&ftTd_2yPftmUNJ4YZd!i<loh(&70$ugb2bes)=m436hI7?^FilV}&igu8rG*E9RD@Y;y$W)gele{?|pU$PZ9}*rEQbi<DoQG3lY#b{HLJJWx2}~gWvB7a!nvkhQ+SoA?Bxy1_wAxo@nLTspn989P7N&YreHI`IB?am*8Ic=&QpVmWezgKWarQVlynD`QjD~GUs3b+d6breV6!^Pq%Yabw7({5hB$`N4M8>VQ#mjw~<nw|I4pWRAt9AFNCNJt!s}IFgNG+7}`dxpNO^@kSoxrrNK{DoFOPjl9*KTZQ*KR(A%|cE$N7l95&BVJ#d5d?mP?}qX-IKr)rN$emy>on$rbXnK`G}*j?K#)pU>q~3;DEU4n3L8KB{u>k2eYcKb<o<a^lRINbz?~sX%p66{RU5IC`#HJy*%ui#dvC6nQmHpgPsPcFdf{)j;p+`B-WTw576F}3#t*(licOfnDlS6IVn*$s0(-T-#FG+orZ7X@!||)G|kdJ>_a%{h_Ylr{Fn!hkWnZ<or5fzSXe<u?FP4i+<;2cD_$TniFFeY9Bj^BO~j<~>a2T9?Akj9p^j5VvWij}Z9*aURGIhP460@_d89}&Bdh6;pM9igWRNjD{B1V>VMwu=BB{kEq%=Gvc*>vBuz|`h*c6j|^^W1gcRWfkJHbY@wcQ+~=d(0bvB^1FIj!EOc;5b5*rFegle1D5(_4tp4D&(kx`UQN`2tRGwr+1eist$BD^{$5e+T`yp@4zq`43;53Q_FqBoPJZK`e<i_YYmh{vu`E*lT*#f<+ra3jZJm#vB|+*?@tKVcj=44F>*nMlU=4)$8P2jGngWtp`tmHSEPN=9KrqS4?SW@mF-aWGj3VieqR`%IOVerNgK(1yL6A;@c4GVVaMZ=fKRsSGFLg=*J@@MZyPv11iieMDYS>P&9`l(dc0|wJ*<?M6TXlyE|9TyjAvTKKDx+iTs@5nmQf31nC3~O@-)0Ln%CdZfF*QlER9%o2qPVMK`qs!H`-CLq>9zw@p*sMS4Qk32t^By_BcgZ||+aN?=H)CW(G~@cSX_JTc0#e6_J3-M8;Q9L)_Ho>hyOW=Sbv(iOX@MN)6Qb-I@7U{eNuFl=vFANj5MssDLSCucHO(iI9})$q4d2%Vj;LFXSs@4n$sE057Hgl7{4rH2pi?ykAJ9VIBc8gd|q1C}c!n}@D-2jakTc1N{d(bn&mQJl@~y)}2+AI+%y+sirQzhtk;roNG|^3TratWA3Z*?2g*HZn!celn%g9$o&s&kSv#8HJFwG@i->)~hRVnHh@2<gvr3H5RMXI?C8T4Too&?RKr)DQ~A#FS~V1y{s)B(imYba2Tuk^z!1jQqi*Sc_>v?CbJ`%lSWtJRdM0gN=_xFOGaU|Caf%E;%z6fpLBOCCUL8D61Tr#5(QI(an?D=)*3fh=rbBDf2;Z1Zi)CBltbhIxNeX}ieB{J|22BCnB|S=T{24taPYiXOa}RP>uxDAL$5I?)&VQBog?ePrd9Ns<M@PDv{UTJXL!tVxUQ&FlVLuJI=i>?n+_dOw+nfN0h({K1hAtG16!f#$1#<bS!>GecsUr2iS7hK398EyQ&W&Lnry5dt80YSWz{tSiZ$pLW6qgtfTl;Gjb!!hpm?QKt(x~oX~#g3EQ(&k<FoN;cTf@*NF&5_9G2DX1)<)uv}L*N!-gW2n7SgtXuP<iko=JbqrjWUI-SPt);7?zB4>3+lfI1DbQBS~jL3|{j2Sz5oefOQv_8+<tqzHC+x7;$#@>i9m1}aq&_wLR2<%Ra2k>ewDU1nq*WnGY=-!&#;%%7M%Jdo%4-M6^K&}lj&|sNL{$;&2>@HZO_*+}bwO-HFhQhgCg9@J%n$2I=;m9T8f<Y~6;})xfw_O^3vF7rAp*1XWX-{C4N|i0|QCrV43$Rr|HH!*0Qle-13Nn#R>hfB;)7DY%MCUeS+jzlrKSVZ4;thza$FC+DJ0h<-ImTh;GDQe5HUN<ad?9s&mLCL{+b^?0FV#@Uswyi+Kx!Bb@Z=T+KV%<metF~zM^K^V>K{g)P=uxE!6}(xC?h<QSWL3LkN*Dmh+mtoM|K#Il2bOB_3I-Lp+?JwXyP$o9JA_ewRXu~!iu9DvPk7hin*s`?*RtEG?5Ll47=4lC;qQiey&#rnXp{I|4@6?kY(yDO$JB{RzrmiGiZw9HOFfdJqZu6KvCv7DqAxGE?`4XMU;U9;y_5t>fX#!HWAa`8G*F;f??USyqsqoopvhyAU<2Y9A)zpz&>v<tDhvLJ6&DNZuXX&nLY5%QcAzo?6@zVabB*@raT?LVEb2XaYYS`onEomb#Z&kt9yDo_5$j<akHY~{m2XuNV&E!U5*%{9i7Y=_+Za@k2|<5$*Ni(SkRg7F9~R{(&3kbnwnOGA?Kfv$NqFq(w5pIbvJx$My{CF`m9emWRn@}i1biURD@c`pAX$s#g?ZLuMj*swOmkH@)2+r#_V7=pC3VbJf0-eVgz$+f-q*d3NkXNaPE>9Q>Ua3dI!S_OUBtv`i|a|wG{Si6+VK#XRG$8B5R#vU@=lJopFKp;)`+mGRN>c$#{8_x&d%*=RI8-*x^4{&ws9-FAa-=(`Sb{`NHLLyMv9AgjK99qjy;L(SBs*q9?`<7r_rue=)N{f4Z{)_1y{13U!!z0by<#o@GS<fyhCois=hX{;Ns!VwR?uds=w&qity;q79E7!yE2VDy$#SyETF-E~12D9<T{4ngo9Dh3P6K1r$3FgSkE0H)SIX8n@<Vd}yi9s%PRB9_-G=M1P!IOhL3v_;y_S@78H`G&q(&$bqEdc(CgScJV==zcDQ_sJ=;l#q^KmQ|!T+&I>oJm`g~Aju;i83TLbPaD!HTADvG{KARg}x=ABCGyISfiY^nK!Jj=N_CzHuv&a;Gp=DdZXbUHDGGzcyarumwnC}5oaSvz>S<z*Y_4$i-;80n2vdJ^Fp?vV*K}m|m4yRaLkNTIUUDSq}7?8FC*oRLa8DYkyn&J#^(B=SpjQEvZAKdJz(S6zrW+imV2NnN=35azPSP{)Xf4dk^e*_($K@q{=(+0CtS~@Dh7SZ)<_j2@RqO03m++;3<Z0O4(?2A)pD0fSu|HXzb#*;J{fKWgKlyG6u0dg-T4@-8@`8BG+(6AF5@ay0H8(xv%n}K+9aZw9Ka<>=QL;GM8$K$K@crS54V(IT)MToVr94-WFm>Z_@0Q<b^D7zJzU*nJpL;_nyhrKf=Da25xHqEgR=WO+Thshv{jlqzC#uy2#tWTYf_ECeYNFFeqcGU?ZT)D&j5dHUiBR+^eb^Jc50^y!*bypsJr5zI-zPo;deHA<OFy|@wU{`{fpb>1)A-?Tr#Jzc$1uJfdicP<wS6JXkktFDhVSNuRG?)Oz@d_{{m~5}cWLdm6IEqQ4pqnwFcp+VHw3rTHkr$XOXn-CtV@!N^yG2_ac*h!vrhJX){tgbMYpz+k(_3@JcB(qzg$gR|MTa*{RX2jb&4?T}beiLa@H1jBtafX6d);w$E5_wT`zRmR4pW4kwTI;g8Yvmp4h^UyLpQ8Btj&sHc>$P8N448sHLA)^Y=vkB1uKCjiM42oo0-b~mEzEhePR!S-ohTnjyF3LC9k_}7=@UpUa_3?k9j-3os5^EAjV<t&53~sN8A)gUlj;3Ky;n`U8QRX^QKNt^jpVN<PluJF<v6(eYGCr7C{?LB;Gc1qgVHjire>~75(^%%pqs_xQL!+bQjTx-px{w35w{4WIV=z$A5-TWB9U2#?g;V`2T<oNgp;`!AI#3IjP@2+tK-W{;0&y*#LMr9jhvIQ*eCv>e=(7)8lu~500yD3o&vu)G~|vcZPXk-4gw60hl?4#fbqa>vui?R+1)ne!q4HJ>dW-Z16e8CB0Moc*j<xBe<BZMY9QtWVQ!j+9y5|A;2P;BJ<tqM2{o9`m39-JK{pzwFt~6+59I8q>YzMOS)P#Nlrs|PmA8zrxp;OqIknOv}^tOY}}kFpJ7piZiru=ygrQf)%LmbaFAU_RC%AP!6L3b0z?=@@6N+wnoO)xV+>bcix_**C4LdY;G>84u(k)%ZTB)6H?L-i*Ep8VCey{-Dm__T)FKRkv|pQ$&vOlBaHD;AqUJGJoB2Aq=GQn8#(SC<`hYIrDSr{()M8S!@P_jobLo45-g?Md0Dw|F+yg{dFN3cv4CFv_#F~{z;G8&r01o7el%sW)Jhl6rF70uNIlGH`{lV;^v7baLqQ%8p)x|7(^=aLeL8yIj7U;*CwVg%fSVD0`a7Hm@W}w~cG>y|*+Hy<JywxOEibdsMgFnJ2rWRO8?{iIJKd3E+qQmbreLecOA!no~e>51yJ^s^>L+!~Q4bhd}s!=qEzV(>OeYRBSqA4pFAiuiBrGb0DTCVq9PfPaMR8E$6hZb2yNAPUIOay`$NI<kjJguN6ePmoL{K!tx)UF^y<4Y;!UcxB=Ofo{=v_`gy?l+>#Qm%geD<z!?Y<BU}n#YYjR9a3kuPVldMiN1F=%rborO;>T3|P$p*;W<y{FW;$op}{JJy5A)bc9o5alZCU8h4r2%5g8G)@F5A@U1I2*A={Lq@!Z4v73l_HP8^RQ@1}NnjEfZ=@i9eYi#ngSAi^<1Q`ow$N@11X*xX^=YXElh3afTW5NAL-F{!R=PWvHQ88qpIlL3Yu+&xVWjN2=SM287Zv!tcooj)H611%qCi^TmAnq+fUGtFOsKvleCPm>TFiA1{pKm2LRA)Gy(sV#u;sX?MsSUhpDYk51fVS@^hON*6t6z(%auT_7uFAT<m{m&_&N8Ejhg=7B|0+tpy`9ZoIEzWCLb*dKI1vMlLum~^JHz(Kj(S-+<j<B_l{uI7n!32DDU}k(b{Dnn(yn^57ScmGRa|A{8g)EH-x_sXEmg3Jxc7w*!F*Rtq)u{nsuKI*%XiIsRJ|mk-M$wP%_-r}*LT+Hes&$syjA8~Lb<vgmwrO+elM~@`eGx?Z`(-6YXk-e)3Hd#$0$Y`_X{+{26v)St%Yx_(2qB&6`oG~r(t?RDP!CYZEC%&$O3?N9;D?|CcO4&9y!oF3M%x_PMh~^r0jjS-bI8FMN!8%Xoo_+<Bn;p%qT#;Gw9aJJBY9AKp_7?We-BP1)(0WI(>~E_yAY*AfVX)styD)HMs42*S(fb{*kTQu2SBM!>Iz8Y&?|e(LA`G%x1|FL<jm?WnL1SeGBP9SKGOGR@9ZIJRdS~*(e5U>8;jFim)2Gnj?j$u9-@?^wf7QG1uDM-eKVr!qBzRdK=dV?vv4#&`UR^2R#tle<k#?4d(%O3x;3|f$#PLO|^`G%(=X(crnW_juAjz@h2scftQR^04o<2F!1I{o)q&sx>3#X*C{}mr-M@w2-9+>0$wIXk1D}I+7UDHBl`c;-pQJABhuaTr4Q@=&d$OC^MQDLdxlA&Tc6S;;82MO72Z-*vFi3CC~n{`bZ$T{SMdB;#iFN|Bt07pzrOCU4Y{tL%;#udB}Euyf<#gRTdF}}T&n3G+uwSU7+uDtLeDxvhUiU0gNr?YLY&Y-gd;*<YMO;*3=ujka~`Mk`(QDb3*4FftoT*4i+0oji*KG!-dA}t!S^OqZ=(5bb7^OTg>S#EUH8VWn@y%wRpE1!Vx=JfyXN?8TvZc3`!y+2F^n{(@$!WgDvki>=jUVClYI3Id-8k0n_cNws`P7BCA$vv-MIChOzAFUpC;sSRNJP&R61q`6(E7K)@j?Xo%O~5+?WqNImb9=SPt;c@`9(khO@DK504!-PHxS~Xt<B|?Kl*q4m)#i4aRw&DD;3Lb=Tewhc(|qB49kVeyH)X7#Fsl&g+<4Z6m7vm#A)7HG-&7Tf>~G46=c4HdKPC2_b`SU%eXGo7zg<Qc$^NQ}}$mqz_d)0t+?Iu#~wSR8^O@Pdsx(Q<WM0JyLdg3WS592`V@NAM+VEe%jAweGEka$WZSH+Uf9OZXb=txoAYzF}*Ldv$LGCs_t98#4apmDY{7JY<$*AC+J>0@T~s>Md2`lvvvYAd1si92Y7I&b2xPG?0HQ;&9C>%aDC@2zix7|W<H%4cND_ws&cI1v<h^H#blK*{^h<N+T%OJae95HcW07MQo9e775XKx2IZX?!Pll5o7o3dIW_=Q^n#l2-8qAm{V9No{{^JtY`!e-Ns*2vI{wCGJ&Xt#u?>=G-^v;0I;R4*l?^?e&PU>C++WWEBLJVEpn~h8(QgxUY&EnRlQgZ0@v4g*hb$j3E+6h-jdXCQapx+zObhs%&$9F6B7<LjkN_4S58nCcZdg8!$|s>e`qYH6HScU-Lk4G3=bEvAfc>ToV|3h)r^3O^4@Nl<){1=qM?W3=T-?B(SwFU*mA9`^MT};H@6!oo9|$qUX+q}+;OU6!MhEaXzw@ynzh8>{?YhKao=*!ZQOsw=>WT>MP~<5`cn~Fz#do_fXJCTDujxm1;dwrVk{Ex%EA}zKT<;sK^_{@FytCox_mOFQ+)_3L$U+9}3d|L0A68U2?wM8xl2s1G)M3U4Dy}?xxFjt<?*y`;Xe^*G(%1Rd)iQU_C5ac4)t<L_3rX4!0>s9KU4XV$#dopgDoV($SW(0~gsd|5$eq&@Pe?9s3Lh#@$bRsIgj#5fg_7Tg8lwZM)M(uJLktjq%8}r2)#cj9a>-D_t`ZK>TS}JmY~uRKY_QTM4wnlSWHX>oA!|7N922wvV=izGqk5X><1}$J5^~{u`1DatPY97&A)@nn{uxfP49@RxiP;++`A7k%6p{=|=}A~BNylmkB3XwGA-`Uu55To>^Tf4y5Z34eK;Y&r2ttJ79>f|U)xwl0Zh?@o4%N>ULYxmnA|lo}vCnIg(FC$UP{X5|WHmgxYZf5Y8Tqpk5Y<OO1ks6}MXQKNBRYUI$v+meY7|HWN7)p^J)@&UG|6vn;FOtyG(eiPXrzKZtE^os$uSn<wc=4@RbOvs^~#}8a&SsWVpg9Lwh-J?xt0yOb@jRCsBlB6Tnxpn*4*}7@N%J7g7@;r_{wu@w`2JO!gv{ZdNLkMvpzy3Pm{9i3(-pjw2EL}@#VPC1gR<*Mg%4hRZH2~Vh*Epo33do*s8V8)<CH!?1<_o-f2=7W3nl3Z-<aa%Myi&m8*|RHgWM<(x|NO;)Y@h*~wQhoOd|ckhzjXs-dl}YqW`MUnu`#KoQ|%;vRR%_4X9;|Gr6t!CS=`w2~3g-Bz`dej{QZm-4HoW~hXR2sM5+aRDxdzMbM!GZ&-!T*A)K)WpGJW7^+@`yh!hie>{WDzLR;&lgjQ@wRH=inEa-pm|HzfZ;9P(buKPa!vH%46p&BYg7;*pBBb8a6uJQGa#l-k-bD!qmc8kpk1%C$q~6im^rav9b#YaV&u?m^ES?{oLrlgDPvN%-Ei}3Nm#qvaR`_(1A$d221S!sz78)g=l}t%tX!rmQ5Ig8FbD(!f6PT0DtQHnz@h@TC1sLpE<-5vV%-M9OaGLmSJQkpk6ulNIcBn%SkVi4B>Z}f%^<i4EM0T5eQ7wa`WSg-B`gNh%=(x%x(pV|sq4eSbztvO4M}fP^KIbNyv&LWqywKR)qZc|<79{|S5VM^&!@@wDp?k%`81sfzQtI#m91YTvx(6(o+96i25lPz2jQ_d1)c_*dkwtl|M!3WZ~sEP>HqjY|L<BE&=X40Y}hh5-%7#b_T%{w9N{Ti*C;)({fRQG41BG)T+wRz{?a^3mJN*GoWTi0!~zZ)L{RiHP39Qnfo7pF1G~<W<<t3Ol^At7ZDL7#5#pP}^t`Gr7HN*t^K>$>>-GUpYc<>F(Kxc#=wiLvBObR~c}1^9tzgHCbPRZ{+;1rm0fBmRrwLTY66aOisJ&~j0#d5jfd<2f<t$Y0($(O2K4LL1)ncevU<F$!)=e-pFELL~CAV$&L^FaCajZaarjJ{oQPZEwF@JdzJjJn?YIWP_zyl&dTS8qlO1MIhExU|%Qhy&%7>qJP83>f&s6jCNkFa!DwI2|IQ0f=85F8FjwGI@D<7va79zV^mD{tIX0EDJwzKiBre(lf(1ip&(<Vd0}&uJqhb`Z2e{^P0ep%GeQ3rQ<Bhzm&KCRSJqC`QCe2q;Dj({Dyhta0S2AQTupNl3<^vZupYs!tf>y|Ez7Yogg?#ayChYcNZ)NphYBv||9^O+K$&O{zArOcN+=P9^ss7CrIsWo;7)N!@H#sHsH9V%ftI9gaXC_UcrESLz#qMf;=HGFq0pi#6~FrTV~|`B;PxKLfW@dE9Va!Q~NeWM>hc9#e@mPD=(Au6~#-SH$+UfHcQc-Xg1niddkeWJ0q^f4mr^qRSQ2C@>RC6nXIKA%GaHQgW;aoi1=g;N`Gmg@CFpA80D}VKE9d!)U)>7a`dMrTu0IFCNH{fkt6XCs~1kKm-h?Sn-$BQ=Yq1@m{WW{Q*rBYL!-40pmi;J_9dYpO04=I^o4Z6N{S5h^xi|gmXGe^$vV9k6}BKhsDj!4@RFXZ=!6_KwoQDWsz3(HXB%iM+&vmajQQ{`=8Q*akgJ7K}q-#a{K6_$5+wnRw{hK@7&>qVaWTeFbMmWFAPCngoR<aH-TX&#vNK1jCWlahNJJ_8qu1TEfxiXudJwE#k4ChO=0z7E;|J!)&RqcuiT2pA77vBKnCaOY9vuHx?Bt32}H{#O49PG%e_&klDADb$zq;2DZZsQZTRUFFgnc6p<}09DAW}`h>D9mpN~qeHuz(pGKK4DV&FRTSq*mqi=4_L0T}W?c5Ay#LZGT3w(=mXBJ9?X`N)Gg^Tx|Z#|367rF+m*F|o1b2p90vv}x)^@+sv=GMM?|`0~8Y7aeQ>?%2KsEX1wSd;j=+^>fZ3-w|og@G^)Z+`gm6Yc>5EgYnyMm1Q#~eY&sGy@a#hVM8m@LsAhh*QRN-eAK8)z3C<gd^<#&@A`~gqK+_+UZ>k?`#AyYo12ty54v(U+C*E;fc99SWkaRFKoiQ^>xfSK=rF3ql)G=6a>QfnCK!rBiPoIU^0ejxN9&{x{^!P(Tq}SoLX5&ob4|PmSIj#Pi_7zfF39$4o9$Y}7Y^`yrxsmi=@ptb*4i);oACb~GaAmFhveEWEHd=u>AppGqF-wfCI#7-8F@PoI*rcGcB9?ucH^4JBC=omQ@edOOt$5Vrsz<owN<-kHF*!Z`{+)HN?>00f(gX|(3SIiwybCK^a8^Pj49@q;y>|FQ!kkjr1U`&DLQb6)Y#1plWTz4>Wdc0E2D<kKFqHWoc0X~G_ojA#E`8>&WHe>X2p+%#X386fiq^;4_O_$AgOav=g&2|*|9&IC$m9134Q4&fUzlmvHBvMZBSs)kLnC5d+(erfgxyareqLUAk<UIlm$K|v;HVJxY@FpuRS)~ocR&P3oIQ)K08k)<`}*Y4gxjvp{`nv&~l;KYngL=i|A=T0Q2KW5a;l!T7uv+uV`XPD}xPJwSE5iof(dc&L4CA=ND(_dV|(u6^3AZ{No}QeJ?X`U}zjSTsR_ue3_k3>c4+(_+UO{9~;r{k=P<V!dmn>UX>750Kx-%o=v_%muyIGugD+E>{e;NRBILXAGkU(hNCEI*v!#9R*^e->x-XW(AtelL&UkJcl}ukmBm`B*9O_8zI@S!buz9Sw?SrkbO6zo!kl;eQZ7h@CqI^ZMY<_r=tw7eEq1yy&*q$P${>kQi2+M5IC`Lxr_;IfBAp07IW~oXMr@l_uc!x1)!lPq=@tF5j^VdiHpRVbLN#9t*kwJs4FrucoR5`3^u!#^M~jOyI=ur7wMiMFk>5X4G`UdRHy<!i^rTi5O;3~~UB)9HX1H{*I13e)eR7t~gk!c5LfnX9X7lb%?b*s|*bhs;G2tjv7hbG1T0_=t=^2*9f1Q#zt5&!&ivjS0fe%vmy3pCAoXo`ZvEnMhy$YY2XY)zTE9^vj|L^}tporL=j!)Awz}h?wv>yn^<mdLewB5<l%NE8heK*Ue$vHZ1PwHOSpzjMfAWw31x~>0C9-cipzS9ABrV(X>UL@(!=h$u}^3NEh$uN&EKKYIO6$>MI#R4H?C>qg<oxy?+dG8!I3w#cQ6cW2SnNFeZ!3adnIwRAMgT)2cK=GF+6LP4x9_qRYgbc#sgz}-a6#J@6cPDX@ZB)%Ldl|7>0flyyP7s!`j2$IKq<B<$8B#yX=g6%k<47>jqWJf5z|*meqYVT!uyxa3tUt5&&#$MLyHa*ZXhCTHiU{>OaF}Bc$4h7DL&?9S%dfWCx7d(5vmtY~+eh$<3z>)0lgx$fK9>D3|L6w|oA+;Nyg&D>_tmQCmpbNsm>ZV)(57)G0h^#+O9{)Sv51|@p<*jmh6MP^h|l`C7Hqb;waH;&uhP?#JpPlj41L*NE?h}qmQEGn!g!fSDO$r=qU%LCK#+aonbGbIMkB-t!Dir(9Z3XUV$7g)Qb2FX{xc?Ldgm=LJpBs_F65}R-d>K@XjA#`lSj1DeFB|7xBU2J+g>4Ro|@yAW-qQt*YU&cx{((14DB5Tr(FFs+>t;r>WXO7>;_Coal1Z14HydWtbKH83%2hRp|-Ihv*BSjFP@TE2Os4Fv{Vmu1Q^5bu_y2s;bZYrAW3utntMWn=D=7Qx_G`#1FVg*+HlPC$;`7_8XheMY#}eQ7+VVwZGvCs<8(C$D%#`(>U+-aSzQ}T+4b_v(dugIKESGabv|EX$b>t)BCLSb6>*t31}@onyt*Dv>Y`|3VW+#vY_iT2%_gu8T>Bin8(3w33Wb`<IGxRd)~9F8sjde=8i{@rpD*b|BNnOW<Z(>#N@O6y3$m$yeStfm+uDkawB^b$14FmF_SQoej7ZCka5h`rkowr@l*9Q`pHO3bk95XE`KZ!6=@1ge-q9m7UV1VGCydhlwA~l5yZ7(g{dF@-nb6s2pr4QP8Rg8jZDLnn0UEv)waa8yZ^{LX3o))4-W1|9#W_#<nCGiW8K&ZzrRyOR8zKg=APNo!44)Da(vJoRvKIVtKX$4<c0U?gJt8D}2I$dgna^7XvH$k}D7<nV8>8ZkeiUtQdnoG9vU!X;oVqHtwOxWpjX?1_{}k7}cqBy9Vy0~F!uekn3Vi1rah}G!RL+f!N3<?xlIQsVWQB-kf;UWcdZs8M#$`*JK$3}!Q2k>u&xmnGxjny^$0wd*#$gAK1|C~hXvM4$22S4#FnBT=_-wUJ^|jyv@Msi-<~*66LXSShW`si~)p|AXv#kqoh&A6Hi9Wy_;^flYiVi-G*zO!BGXG>am<iaP86LwSM+<7@lpw|yNaHITZV6Kx@y=++*j@TC089w7?h;it)hd|}*>eS`(vB8QmQ0n7la^0(AmCpDUry8Oewva%VhA~gx5nAE;XmSgn+c~KgmfLpWiXcO!dRBWxLF4V^3^wS9Ja*gV-C-F(@_+ky;}t{0#=DoA^Cun@d(Yr<pBuAQA=^bba_LeZgO&$>ng*|%aMT*km;&L&*j&GLPM5a`dbqF)<l&F?MH-TU1(+Ue$W1JMs{lc`;lP(Na-%Obgkxfqa=9K&y1-0l~qB^s->UGF3W=`R!OxWj|2Vq@s%6DXr}orE@p9}Gl4OI@2L?T?+4U?W&LRLS)>Bx+4S}xoAs@_xHXDVG7ZldvvnA$h?FZX)6Z-dL;X&&5_Mp6oD*BLb4`3*w;ev#r(%y$q3yQfeB`bL+W7?_Y3qMkyXI&o`Hkg|JT<%tg)^aB{#kaO%?mTLtpIWtj@hVbcER`nd;SsSI+U!g0~MNNtaBZ8R;vbMj^kzDU#=Ek#7YauF00Ko&AQe-gU$+7+yVlXcceDhqPKuxi7?u3lvHcn8BHODDXC2ac#~<DG^*n=W&ifyIQ^^G2qGygzEbnF_nngyj|ZY#=jUMSCcrh?C})7=Ey_H}#_y6Dt;r9!Ys0#Gg|$DO<$d&drr1d)Xudzz<i#o&J5Yw%IKdfQ4aP31;CM9@6|Nn=G)1kc=S?h}iA~R0-Z;PoAO7stHGSxn3%yrWN=zPmD6Wmn?*5i%lX@-sJ6m+sqW|$P|2s8GF5<kFPf;y<I?tw_xi#j1%IK6rO>NdcnI)5AOqWH{$w-|ya8iwzCnMM@PbP!I1e4F5Ym02PpX3j*sW6wd8)IRPK$MXqJ&BI331w`Wb&j<Gr%W8heR~a90%RRNdGo`MPkwlQ`uh3FlV?v(p1>jiQYptpH!H?v6dNT;O@wYjUrMbz)C?~Xtj;{P9$Qd?UAvH-7|&;x<BDwLEFUcO7PMZ6aEm$=g&M=o*K*9qUaYoe#!}6KikUsrm16^tW5qmH`r)})QeuUv{<=<Vv<%kp$K=Ih^hZ{V6^Nk60)1pQWRT20p`$|WfBftJ%kH`V`Y$!hl-A*@td36dLAq8HldQ8lsSIC2kXFTdqCzFXO0Wg{QvFk`D|o`xr(kT6f5$M!GJLO!tY+r}S)IGhiK6D`8IeiZ^zZV-Y$|%ONX}-Usv;3i>3vwqt&^Z3WqH$QDJ&<venO}rBW~vgt(Yst|D_5pWa{kp*NF4IW*|t#sO}pHaZ4g&G~i@I)6_<%)m<lEI4&+|(AISquO>iNvcbOX)+#!-d_J4yGh4fkciH)(_(7D|{~h;9Ptv4f4j-Pun+6Z8=mqZc8a&#<sKrqQCD6~3ur1Ykg&s+R_7{us_;|h;WVtNwMCO)bap%qn1aA#;e*#dAc!U}?zLg8>?aPBlQUG<K-M?em64cK`0EaVIp)*S_^2@Y-M<{geH14F>EvGs`KFKZ+L?6aD!{7O0ZhmmI9%yUYAJqw3?4$@V=4;=b*cQ&KjWBBx{R$WIw$^RJo?O48SPoUQBlt@i1vFF?aKiun@2Rmo$<^Zt?ck?mWK=v|6iep@TnD<h?Sew9zG3CgGmTI`e^=U^G`=jB{7q3R*vW&}X)!v<e|YyJdMQ~nEJ*iCDOe@lTS?xyHX7E5jypPy#VY;)#NgbP`Bplu&Qe{4GI_?)LWN7!=1gepGf(=T#F@ul6}lFz-<e+vVTWru{*Iyf!kMyZx}H0tH^tI%z+a0oNeDnCYl5J{XFGmD?!p);_QTY#ms4pac#r{&q6*072m+@OqO(509zciq=O&R@!=JKdQaa0aJ9X@~Q}0#-p46v61WfFS5fMZ7Ee_NnlNzZAH`&&;iKT@nSSPYz$S&>w@9x^0n>dpA|9px?SCvSIBxKoEWH~??%mprxP?iZ72yv~YRkUYmSGT*yF_gdib@x1WUi*+NldDVJ8P(3ar)Q?8r~B7h(|p%9Tfb?0yMtcOvG{1);VX9$ocO@;OW1{)X%I}|5-Xa)$s;oh{vGH37^ggnubQZLdi+?Ae3hWpmOFeW)k7MraCy0Crrz&RE!D8I-)ejP{@!5N@9*y%;O%y|KN#!{4-R&|(;AUZ0K8<c1$Xbg{=weC;Jf~Td@8!px|C=gTEuN{9xB(sMU0*}(C;R?7d7Xh*MV=XL%o(&RY<gz1AIddH@eauzr98}4;HYj1Q3A8<bHY8%;i=NM7=z^ZPMK74%^<I?gS;f$sx813-?*!J!fGn)*I7CVw;Ge)`zLg8!8Rw1w{t^wzt#kD<#SUaIKsXy^?0HdjM_kboYj4RlK_*CRsj6kXQHGsFNA0I+<2Z-qJW+D|cistadQOY7eZsN_w(SMTR|RPs-zQt=s{=h$Ki{7-e3SJ6aZIZhPN#_nq^tJNY~k>jVKT`$M=`e*nS{pm^IG;#|W2`yW402g#nIDc9AYr9{bFb^lnz=RR=o74@Frm2}?d>>&6Z{J|Bzk2UNY>gmaaC}cFXCwpJu2#*^PD^K2%Xgj40Yu_%eIl*hCcWRV2+~2kGeLK79=C0-6EgT!SYBN_QOwK^z0kf0<<~OzvD7D)iI61-~N<jrftYBED0#uX1XwQHlg4F8&E^<_>gh+TW8GMkSwZj4Y*UJk!T*0*+m7fKcAGG7>1pY%1d=3(E8k1mb$gcIGXx4J6E^@3Am&`AoeePI}Rea4bJ${Kdn()hZ3xq47GylM+T4X036rbr`jI*VsUu)?wn;$hpmXdIEnsq!&c|!?J=!#3D;XHzsbMp?OoUIwojB^hh`y3OiBq*7WI{VMT^FPr*d7K5yCVTZzISmEMNQt5=-gQ6uX{-P{Km73fZ&$x{y57eJ5C3ShSKB09HkBN|r7Y>p@V8_w$U0>|A3nq#X-ogH`gVF<k6bgncVR+?yeN2QchHz5@_86d-@Yt}{Y7^#9qJ|c1UHmfv<0{q%MC?TeW-;#jw2J?27MRo5bZ(B9d|L(p8kVwMlo5r5??&vGgcss4wME!7NMkH#DptG`Pd)r<rlkC;y=S<W|K02E8EAg(3-d^LGIBERti+|y4I`6)<L&3Ag!?>EZzD0zvAHFSo-Q49onB1M>1SF!xt*~afFy(j#S%56s?;&Yp4L3g;^(yJ0hB*I(G%3q+2=A{`(+_5qEqUrYXG>3O^j~pX%{yX(#or=D^jk*YSM>mva{5%Z;~MT>cS89$Y=|>(6YqXBJ&(Nwwr)d7a5*EqNK*!P!fYycugR4;EJv5!*DW1(c*4J@YEKg1rN7X7>rEK!jRsC~gNVgEcJHBQXx8O9lCxjTwwBEp$+;ISwaqH{L-{V2>?!M{2;06qVc^%FE2Aw8u#WWKGtV(?EW!Pln<m81sw<8F2PpmmoX+ULi%4nLP<oICy_PPlE(G*fGPhk9xeFD?fb^PNzYHYem2Q%jZx3`~;Jt;L2!6(euFgk}ycsK~eR%^-1b5J@`8`G9U|sLoM&zkvBK6?dh(CygeKl|0%SX`Iis9kKGAVoSo2{uxc@gJ#**lk`;t%5H~N*JJ&2uRc|!1mqg5-K6Zajzl<&zv^U%fbBh`+V|g9g{8g})vep!vKKYI2y&JQ+&X<bLgJPd1-L|qj!>$XG>Jo)lUO?m|mA0MpB%qvnR-xvrI<p1Xoq4rlM<CTgH*LIRk-Bb216pvo8mnz%#UuLLW&o$@sOX|(xFN6SiYr}g%e0-_^J#P(`Eu0LM%@#dAt_W$P(3<SI2!+Re0Kc&A4hLrou0ipIyrhhHVT^Vy4qSW(2bp`9E%&h2$PU9sgIjRNL{aS-7u2W(4hH-Wkw_=j|7=mK7}O{SP-qc^n#~No@zwn7SZizPtrojd6A}8^$c~G3~x-@(vL3vg{X-g;<Sv_-B4I<&{jrH>JJ{U;!*HtCJLXhbc35<ZG$K$@<7oq;dCUcYGV&a`S5OJs5ZAvS>e7x+eQP?34|e4!>qfFiu6%#|J3HaI8!@>`$tjFb8fU&p)g!4U4=RL0kJrA;gp#kX~foyl1faJ7G!#kMoRRl7U6Cb>HIjJT(AHYr~bK$*$<oE)5`ZkG;zD=KvqJ!D0wgBwYfD!JQ4Lh>!K{kz9RYZY8<vukjkXc23esubV<fAr>iuh6XS-C!QYm{{r`du{=zZ%3)68z^!%bUcvPN?cpx9H(+|J!{k`Cs-67fndoa5tFZJP`_6>)3W0BEx#;3k^Fq;UDRZCbn_sfHw<n?tRtBER8BZ|3NgAPnXPENi91qPqb(5(p)mDxaX(+?wrNLvLO1dN_f%o^otQ)LDo2i1?LXlkHxGw8Ujj6u$Q9b9^fb|o)HH@zp_X0dySxm6LyYO-8^%5FvUZOpo^n!@fdVshF&QGSoA=qQv}ZtA);Vv%C5FCdX#`(d;;%CrDE!on?HiJX45l`0$_Bo{_Df+8dOyRLX_qw$csUSrKES|Fo5e1=M`{4u|+WKw#d?rj|Lt0*Oi>=c3dIO0H#YFfqEoJc<<m?SsmcAzh3VIrX~dbgfV&W0tn-{=;?9Oke(+Tq{$DqsatkHaK&a04zoZIuSxC$5rVlT+8my+cu6uhVe^!?f}v7%@Q0&rH`4taDRsvi$7SbJF>#_jg?^8~dotpWv80HNFb7$z0oXwb&?iG~iWXS~M%AO)hwq<|ntg9M!!883A8v5autUizc9d6|!(<LG8Om9Osj=BHGK4U8ixpz%#cgV|6`XVZ1yL@cbm0qI=e}qhoKm6mh)}Qdr>lh`3%Y*)uKpROQ1Ghkrr!o%W8T9&k%`tzqH6ter+t80hM`oEI#ufyA+?rB>j2zLJIwot_!x$y@5ZS~B&o4E&VunV-fn%-Cy3NwM*iSk)GY?iSyOP-?aAqRJ?ZcvgqjnzJKal~CR!XT=<Bb@(!*TP>*;78i3cHlmJIsiy8j!NaZgTX4*}Gv|0Sh!_-4SwJ#$qb}l1Jg5WIZ7rr}X}Gu`;0RgLR3J%qj-+kuwn%anCN;Gxm~)meN&UX@$+&~m2r@+N>K8_k5357;$R?{#1J`h6T!<P2Hnpwy9iMM|ViosM#9yk_RXrq7jW|IKiU35>huF88T(!<HR$)}H_xNf(UeP`8zW!x>zM@t);49H$%ifk{QpKtQv4H8Txn?KTu=kfwYkCMk)>8KXUR8njA4}X^-FFd^xwuk~^RlsQ7@8MW4w)>(yTA7Zs{mSbuYG)o?4TX)q4>5!=^aPZ-5ne{^!&;-K|T@Y4a}05f&`dN&|BD>m)_r@-hD?~y$#yR;?>$M?R59{)^CX!fv??I2U_cIK*Nwxu%w)Q3p>7qLx@Mj^qyT}xMlR&%#cZc0cn{4YPnUQ_bW)bFXANpjLJRuyznEBUWmN+EnQo7nX&kR*Y$5F@{Q^dy;7NXl9Gokr4IEmi_DIt*p)wJeUDFB4q;1s2;1+u#Vip#)L)@zSF6?*TcTR7ccx2ne%_FrpR39F*+I^nW(<+cCYt&{Xp`|VMadz9;FnR>gc`h#ovjVT#)tj3H{3^&Y4E>7delQwKXC$(^6-IvIInFbq%WhIq>g^sLpy(<%0B(8?8~L3C>?LXl}%^+!rt`ge`;U0c>O^Bp8Jd0Ex5ayF_kZmaD4-3B14XprGDq+b?;Kt7riH2CT={N)f3w`u?F}HRwo=>ryQ*OXflbDDFUo`-+0d%5<62RY9ZAb2=|M?pVkuC5Eh(2(y@}I;+s;rTZB_G+(L{CFb0=VmFwl!?0dtq?lps})PP3E)-7yw7Nk6xwv-Sox@V__eeN`nMEh`<P*>DXXjcIcjp$p20&O!3rX0^5n*6Bv1qrWIxh3)tqIXVJvI;aCH7Q*PF<-j!Zi^hR_<!be=ZKgpq64&w^UA0J>_<sXC9HsqyH%W9jXWTKm*iI?nyLZ84mCBd9geh;9XHUX7e^~C)C$)O!fL35!<li?!+G@WEM5RFovi{8^3!h}4_SqcAf3}QpX~P^4G-5W_le&(9_^XO;JN@Tclg|(G6RFM===xnP+@lM<b>@r0tb)bjXrX7!xo-X%t*L*$mNc3x^?#5Exj3`Vux*3+cgHQ<wxl<_U&oLzK&SgTNyrCD}_-;udg85cb?(sy?6d%A(UNhZ+!a7`x!$Rzead-Z|u*4>>32EA1HPsdYfpnmLMrzRv8xb+Ru|^*!5d@s5H<4EMWXi)urq491%!{g}x<$bcBQL)5wLOaJOX2gJ>{LtgC0GSQ^aEqEuklYj(@*dY;Y2_A7=@t3Z6&H9MquWhiJK)9(_J!VtZUx~f88BT={31RG^sU>G>IuNJMyaNux9Sl|9BRfrT)c|Mh{kWyHuI(K_JGW<FYtIojj)q}EnU<Q_7rw>}(`3>5(;?i$_^4*9AUqdp%0g7;McQQ0HmfWp5dP{@mZ?WpLZVi?)A9n9(C^rAIhg}f$?q>6$>bn$Fm!y<45v1=nTxiIEOFy~xI11V~9s@$~IBuHP6pup#?<tAr_!^YOlX%fmj%o&h_H=uIX?cb2(>YJy{ABh?ld0F_IEj7kIjbvZe6GB0psDd0>=G*k<xLt!NJbY7odz}NG+EYyb#n7%qn);vr^3ot&&=1#8Dp-IfitJABsDUJBUWiO24guAW8>#!;*Z(cgHZy#bH-v(jL|Eih`CiYL6C^1J`M|SCKz3_)kUGmBIJ$B5mnAqK%9NHyPP%9SjYSh2Ytg8pkub=Y+~2)#B0#MI6c{-VTa(DaWi-a%7|qxPXGs93T?H_4)2DEc<1po*We&@XZ5oYw*8e@%V;0E#4O^8X8%uoM`9x>)$HxTc2l6-Y@Sk4O0&){e$4-Y@V>ksgX{Ac^~d8mR5H2DVD_G6$>PC#?;-o~tN1aVhqLU#`znBli{N@1Uq$5>tC^3okvxtx?KPzRL@fTq!blNG-7J2)TFC$>BO@pe)sEDB`O}-Xr?i0Or_<;EIz2jheq`N!u^_ZGfuRCXuuOo!wf>Lzs6hRLk+~wP=ue8w+7Bpl9L)U7Mb<RVf}oos9jR8uGhEF^T%q`vTMvgDclEk<SDjtEQ8b&xNjel3gOEF&hiMm$Nf;6{Dy`bQ(E^a>QBeY0^(jcyivYeIakPYy{i&VTpBtULr&asRUyTY=Sh-aa<2c^M$pV(xc#;I@Ipg}u@&hX#U&GE5PB`kot8f|O$|*=_OEfDz^(pGUp;%E0D@XpOFQZAkgtfraN6xS9du~94k>eZ7TZAz)DokPJra=azc^Unic0b%9$su-Bl)y@X#5-kz{c8r)JhDG=T1n*kk@CBp<BM_kvwKoN&GDn)hRE1R3Cg4(iHNO>tq27}1Y@ifm>24M1>3^#EO?ft!oj#;;7tW~Rxg3Aa}Q&L&#=<S=h(cu2&ZK=y9(XLgm@y@J3OT_c~L3iG1);7I^G56KfDsI4Nc|!%lYtb0(BkUtMrcE4A89r2!J2HNNRT5P%y1^COEuz)55>sKTIb{xXK>GFZ4dff9Kh9@%Y|<0bp$tL;')).decode('utf8')


def get_studio_html(mode: str = "page", initial_context: dict[str, Any] | None = None) -> str:
    """Return the complete 100% offline self-contained Studio HTML5/WebGL2 application.

    Args:
        mode: `"page"` for the wide 3-column OrcaSlicer tab, or `"dock"` for the
            compact right-side docked panel beside OrcaSlicer's 3D Plater.
        initial_context: Optional initial state dictionary (`lang`, `theme`,
            `printer`, `builtin_presets`, `user_presets`, `params`, `export_dir`).
    """
    norm_mode = "dock" if str(mode or "").strip().lower() == "dock" else "page"
    ctx: dict[str, Any] = copy.deepcopy(initial_context) if isinstance(initial_context, dict) else {}

    packs = discovered_language_packs()
    norm_lang = resolve_language(ctx.get("lang"), packs)
    ctx["lang"] = norm_lang

    theme_raw = str(ctx.get("theme") or "dark").strip().lower()
    norm_theme = "light" if theme_raw == "light" else "dark"

    fallback_params = copy.deepcopy(DEFAULT_PARAMS) if isinstance(DEFAULT_PARAMS, dict) else None
    fallback_presets = copy.deepcopy(BUILTIN_PRESETS) if isinstance(BUILTIN_PRESETS, list) else []

    boot_payload: dict[str, Any] = {
        "mode": norm_mode,
        "initial_context": ctx,
        "fallback_params": fallback_params,
        "fallback_presets": fallback_presets,
    }

    html = _STUDIO_UI_HTML_TEMPLATE
    html = html.replace("__GEOMETRIC_JS__", GEOMETRIC_JS)
    html = html.replace("__RIBBON_JS__", RIBBON_JS)
    html = html.replace("__VASE_LOCALE_PACKS__", _studio_ui_safe_json(locale_payload(packs)))
    options = "".join('<option value="' + _escape_language_label(code, quote=True) + '">' + _escape_language_label(pack["native_name"]) + '</option>' for code, pack in packs.items())
    html = html.replace("__LANGUAGE_OPTIONS__", options)
    html = html.replace("__INITIAL_DIRECTION__", packs[norm_lang]["direction"])
    html = html.replace("__INITIAL_LANG__", norm_lang)
    html = html.replace("__INITIAL_THEME__", norm_theme)
    html = html.replace("__INITIAL_MODE__", norm_mode)
    html = html.replace("__ORCA_VASE_STUDIO_BOOT_JSON__", _studio_ui_safe_json(boot_payload))
    return html

# ===========================================================================
# MODULE: vase_studio.plugin_main
# ===========================================================================

pass  # [bundled] hoisted __future__ import

from collections.abc import Sequence
import copy
import ctypes
import json
import locale
import math
import os
import re
import sys
import threading
import time
import types
from pathlib import Path
from typing import Any, Callable
pass  # [bundled] resolved intra-package import

# Intra-package imports (stripped cleanly when bundled into single-file PEP 723 script)
if "normalize_params" not in globals():
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import
    pass  # [bundled] resolved intra-package import


# ---------------------------------------------------------------------------
# OrcaSlicer `orca` Native Binding Import (with standalone fallback stub)
# ---------------------------------------------------------------------------



def _open_support_requested(data, notify):
    """Open only the fixed support URL, only after an explicit link click.

    Keep navigation out of the plugin WebView so its current work stays visible.
    The host's normal audit/permission checks still apply to the browser launch.
    """
    try:
        message = json.loads(data) if isinstance(data, str) else data
    except (TypeError, ValueError):
        return False
    if not isinstance(message, dict) or message.get('type') != 'open_support':
        return False
    try:
        import webbrowser
        opened = bool(webbrowser.open('https://buymeacoffee.com/victorfernande', new=2))
    except Exception:
        opened = False
    notify({'type': 'support_result', 'ok': opened, 'url': 'https://buymeacoffee.com/victorfernande'})
    return True


def _build_fallback_orca_module() -> types.ModuleType:
    """Create a lightweight stand-in when imported outside OrcaSlicer."""
    mod = types.ModuleType("orca")
    mod._registered_capabilities = []
    mod._requested_permissions = {}
    mod._plugin_cls = None
    mod._saved_configs = {}

    class PluginType:
        PrinterConnection = "PrinterConnection"
        Pages = "Pages"
        Analysis = "Analysis"
        Importer = "Importer"
        Exporter = "Exporter"
        Visualization = "Visualization"
        Script = "Script"
        SlicingPipeline = "SlicingPipeline"
        ResourceTexture = "ResourceTexture"
        Unknown = "Unknown"

    class LifecycleEvent:
        NewProject = "NewProject"
        ProjectOpened = "ProjectOpened"
        ProjectBeforeSave = "ProjectBeforeSave"
        ProjectAfterSave = "ProjectAfterSave"
        ProjectClosed = "ProjectClosed"
        ProjectDirtyChanged = "ProjectDirtyChanged"
        SliceStarted = "SliceStarted"
        SliceGeometryFinished = "SliceGeometryFinished"
        GCodeExportStarted = "GCodeExportStarted"
        GCodeExportFinished = "GCodeExportFinished"
        SlicingJobComplete = "SlicingJobComplete"
        ObjectAdded = "ObjectAdded"
        ObjectDeleted = "ObjectDeleted"
        ObjectTransformed = "ObjectTransformed"
        ObjectChanged = "ObjectChanged"
        ObjectRenamed = "ObjectRenamed"
        PlateCreated = "PlateCreated"
        PlateDeleted = "PlateDeleted"
        PlateSelected = "PlateSelected"
        PlateRenamed = "PlateRenamed"
        PresetSelected = "PresetSelected"
        PresetSaved = "PresetSaved"

    class LifecycleEvtCode:
        Ok = 0
        Warn = 1
        Error = 2

    class PythonPluginBase:
        def __init__(self) -> None:
            pass

        def get_name(self) -> str:
            return ""

        def get_type(self) -> str:
            return PluginType.Unknown

        def on_load(self) -> None:
            pass

        def on_unload(self) -> None:
            pass

        def on_cancelled(self) -> None:
            pass

        def on_lifecycle_event(self, event: Any, ctx: Any = None) -> None:
            pass

        def has_config_ui(self) -> bool:
            return False

        def get_config_ui(self) -> str:
            return ""

        def get_default_config(self) -> dict[str, Any]:
            return {}

        def get_config(self) -> str:
            raw = mod._saved_configs.get(self.__class__.__name__)
            if raw is not None:
                return raw
            default_cfg = self.get_default_config()
            return json.dumps(default_cfg) if isinstance(default_cfg, dict) else "{}"

        def get_config_version(self) -> str:
            return "1.1.1"

        def save_config(self, config: str) -> bool:
            try:
                parsed = json.loads(config)
                if not isinstance(parsed, dict):
                    return False
            except Exception:
                return False
            mod._saved_configs[self.__class__.__name__] = str(config)
            return True

    class BasePlugin:
        def __init__(self) -> None:
            pass

        def register_capabilities(self) -> None:
            pass

    class PagesPluginCapabilityBase(PythonPluginBase):
        def get_type(self) -> str:
            return PluginType.Pages

        def get_ui(self) -> str:
            return ""

        def get_icon(self) -> str:
            return ""

        def on_message(self, data: Any) -> None:
            pass

        def post_message(self, data: Any) -> None:
            pass

    class ScriptPluginCapabilityBase(PythonPluginBase):
        def get_type(self) -> str:
            return PluginType.Script

        def execute(self) -> Any:
            return None

    class PluginResult:
        Success = 0
        Skipped = 1
        RecoverableError = 2
        FatalError = 3

    class ExecutionResult:
        def __init__(self, status: int = 0, message: str = "", data: str = "") -> None:
            self.status = status
            self.message = message
            self.data = data

        @classmethod
        def success(cls, message: str = "", data: str = "") -> "ExecutionResult":
            return cls(PluginResult.Success, message, data)

        @classmethod
        def skipped(cls, message: str = "") -> "ExecutionResult":
            return cls(PluginResult.Skipped, message, "")

        @classmethod
        def failure(cls, status: int, message: str, data: str = "") -> "ExecutionResult":
            return cls(status, message, data)

    class NotificationLevel:
        ProgressBarNotificationLevel = "ProgressBarNotificationLevel"
        HintNotificationLevel = "HintNotificationLevel"
        RegularNotificationLevel = "RegularNotificationLevel"
        PrintInfoNotificationLevel = "PrintInfoNotificationLevel"
        PrintInfoShortNotificationLevel = "PrintInfoShortNotificationLevel"
        ImportantNotificationLevel = "ImportantNotificationLevel"
        WarningNotificationLevel = "WarningNotificationLevel"
        SeriousWarningNotificationLevel = "SeriousWarningNotificationLevel"
        ErrorNotificationLevel = "ErrorNotificationLevel"

    def plugin_decorator(cls: type) -> type:
        mod._plugin_cls = cls
        return cls

    def register_capability(cap_cls: type) -> None:
        mod._registered_capabilities.append(cap_cls)

    def request_permissions(**kwargs: Any) -> None:
        mod._requested_permissions.update(kwargs)

    pages_mod = types.ModuleType("orca.pages")
    pages_mod.PagesPluginCapabilityBase = PagesPluginCapabilityBase

    script_mod = types.ModuleType("orca.script")
    script_mod.ScriptPluginCapabilityBase = ScriptPluginCapabilityBase

    plugin_sub = types.ModuleType("orca.host.plugin")
    plugin_sub.storage = lambda: str(Path(__file__).resolve().parent)

    host_mod = types.ModuleType("orca.host")
    host_mod.app_info = lambda: {"version": "2.5.1", "language": "pt_BR"}
    host_mod.app_language = lambda: "pt_BR"
    host_mod.preset_bundle = lambda: None
    host_mod.plater = lambda: None
    host_mod.model = lambda: None
    host_mod.selected_printer = lambda: None
    host_mod.plugin = plugin_sub
    host_mod.ui = types.SimpleNamespace(
        NotificationLevel=NotificationLevel,
        create_dock_panel=None,
        create_window=None,
        push_notification=None,
        message=None,
    )
    host_mod.preset = types.SimpleNamespace(
        process=None,
        printer=None,
        filament=None,
    )

    mod.base = BasePlugin
    mod.PythonPluginBase = PythonPluginBase
    mod.PluginType = PluginType
    mod.PluginResult = PluginResult
    mod.LifecycleEvent = LifecycleEvent
    mod.LifecycleEvtCode = LifecycleEvtCode
    mod.ExecutionResult = ExecutionResult
    mod.plugin = plugin_decorator
    mod.register_capability = register_capability
    mod.request_permissions = request_permissions
    mod.pages = pages_mod
    mod.script = script_mod
    mod.host = host_mod

    return mod


try:
    import orca  # type: ignore[import-not-found]
except ImportError:
    orca = _build_fallback_orca_module()


PLUGIN_SLUG = "orca_vase_generator"
WM_COPYDATA = 0x004A
SMTO_ABORTIFHUNG = 0x0002
ORCA_OTHER_INSTANCE_DWDATA = 1

ICON_SVG_CONTENT: str = """\
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" fill="none">
  <defs>
    <linearGradient id="orcaBodyFill" x1="13" y1="10" x2="50" y2="55" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00E5FF"/>
      <stop offset="46%" stop-color="#00BFA5"/>
      <stop offset="100%" stop-color="#00897B"/>
    </linearGradient>
    <linearGradient id="orcaBodyShade" x1="12" y1="32" x2="52" y2="36" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00E5FF" stop-opacity="0.32"/>
      <stop offset="45%" stop-color="#00BFA5" stop-opacity="0.0"/>
      <stop offset="100%" stop-color="#004D40" stop-opacity="0.46"/>
    </linearGradient>
    <linearGradient id="orcaRimStroke" x1="14" y1="9" x2="50" y2="56" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00E5FF"/>
      <stop offset="55%" stop-color="#00BFA5"/>
      <stop offset="100%" stop-color="#00897B"/>
    </linearGradient>
    <linearGradient id="orcaWaveLight" x1="16" y1="14" x2="46" y2="53" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#B2FFFC" stop-opacity="0.92"/>
      <stop offset="50%" stop-color="#00E5FF" stop-opacity="0.78"/>
      <stop offset="100%" stop-color="#00BFA5" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="orcaMouthWall" x1="18" y1="8" x2="46" y2="15" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FFE082"/>
      <stop offset="52%" stop-color="#FFB74D"/>
      <stop offset="100%" stop-color="#F57C00"/>
    </linearGradient>
    <linearGradient id="orcaMouthCavity" x1="22" y1="9" x2="42" y2="15" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#6D3605"/>
      <stop offset="48%" stop-color="#B45309"/>
      <stop offset="85%" stop-color="#F59E0B"/>
      <stop offset="100%" stop-color="#FFB74D"/>
    </linearGradient>
    <clipPath id="orcaVaseClip">
      <path d="M18.5 11.5 C18.5 15.2 20.4 18.2 19.6 21.6 C18.4 26.5 12.6 31.2 13.0 38.0 C13.4 45.0 17.6 50.6 21.8 53.2 C24.8 55.0 28.2 55.8 32.0 55.8 C35.8 55.8 39.2 55.0 42.2 53.2 C46.4 50.6 50.6 45.0 51.0 38.0 C51.4 31.2 45.6 26.5 44.4 21.6 C43.6 18.2 45.5 15.2 45.5 11.5 Z"/>
    </clipPath>
  </defs>

  <!-- Subtle CAD Plater Base Ring -->
  <ellipse cx="32" cy="54.2" rx="22.5" ry="5.6" stroke="#00BFA5" stroke-width="1.25" stroke-opacity="0.48"/>
  <path d="M13.5 54.2 H50.5 M21.0 50.0 L43.0 58.2 M43.0 50.0 L21.0 58.2" stroke="#00E5FF" stroke-width="0.75" stroke-opacity="0.26" stroke-linecap="round"/>

  <!-- Sculpted Organic-Wave Vase Silhouette -->
  <path d="M18.5 11.5 C18.5 15.2 20.4 18.2 19.6 21.6 C18.4 26.5 12.6 31.2 13.0 38.0 C13.4 45.0 17.6 50.6 21.8 53.2 C24.8 55.0 28.2 55.8 32.0 55.8 C35.8 55.8 39.2 55.0 42.2 53.2 C46.4 50.6 50.6 45.0 51.0 38.0 C51.4 31.2 45.6 26.5 44.4 21.6 C43.6 18.2 45.5 15.2 45.5 11.5 Z"
        fill="url(#orcaBodyFill)"/>
  <path d="M18.5 11.5 C18.5 15.2 20.4 18.2 19.6 21.6 C18.4 26.5 12.6 31.2 13.0 38.0 C13.4 45.0 17.6 50.6 21.8 53.2 C24.8 55.0 28.2 55.8 32.0 55.8 C35.8 55.8 39.2 55.0 42.2 53.2 C46.4 50.6 50.6 45.0 51.0 38.0 C51.4 31.2 45.6 26.5 44.4 21.6 C43.6 18.2 45.5 15.2 45.5 11.5 Z"
        fill="url(#orcaBodyShade)"/>

  <!-- Helical Spiral Wave Ribs (Clipped Inside Vase Body) -->
  <g clip-path="url(#orcaVaseClip)">
    <!-- Deep sculpted wave valleys -->
    <path d="M15.0 14.0 C13.5 24.5 21.5 34.0 26.5 44.5 C29.0 49.8 31.8 54.0 34.5 57.0"
          stroke="#00695C" stroke-width="2.4" stroke-linecap="round" stroke-opacity="0.45"/>
    <path d="M23.5 13.0 C21.0 23.5 30.5 33.5 36.0 44.5 C38.8 50.0 41.0 53.8 43.2 56.5"
          stroke="#00695C" stroke-width="2.4" stroke-linecap="round" stroke-opacity="0.48"/>
    <path d="M33.0 13.0 C31.0 23.5 40.0 33.0 45.5 43.8 C47.8 48.2 49.5 51.5 51.0 54.0"
          stroke="#004D40" stroke-width="2.4" stroke-linecap="round" stroke-opacity="0.50"/>

    <!-- Crisp specular spiral wave crests -->
    <path d="M17.2 14.0 C15.2 24.2 23.5 33.8 28.6 44.5 C31.2 49.8 33.8 53.8 36.2 56.8"
          stroke="url(#orcaWaveLight)" stroke-width="1.75" stroke-linecap="round"/>
    <path d="M25.8 13.2 C23.6 23.4 32.8 33.4 38.2 44.2 C40.8 49.5 42.8 53.2 44.8 55.8"
          stroke="url(#orcaWaveLight)" stroke-width="1.85" stroke-linecap="round"/>
    <path d="M35.2 13.5 C33.2 23.2 42.0 32.6 47.2 43.2 C49.2 47.4 50.6 50.5 52.0 53.0"
          stroke="#00E5FF" stroke-width="1.55" stroke-linecap="round" stroke-opacity="0.68"/>
    <path d="M12.2 28.0 C15.0 35.5 19.8 43.2 24.8 51.8 C26.2 54.2 27.6 55.6 29.0 56.8"
          stroke="#80FFEA" stroke-width="1.45" stroke-linecap="round" stroke-opacity="0.65"/>
  </g>

  <!-- Crisp Outer Silhouette Contour (Native Contrast on Light & Dark Tabs) -->
  <path d="M18.5 11.5 C18.5 15.2 20.4 18.2 19.6 21.6 C18.4 26.5 12.6 31.2 13.0 38.0 C13.4 45.0 17.6 50.6 21.8 53.2 C24.8 55.0 28.2 55.8 32.0 55.8 C35.8 55.8 39.2 55.0 42.2 53.2 C46.4 50.6 50.6 45.0 51.0 38.0 C51.4 31.2 45.6 26.5 44.4 21.6 C43.6 18.2 45.5 15.2 45.5 11.5"
        stroke="url(#orcaRimStroke)" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Warm Amber-Gold Open Mouth Wall Rim & Hollow Interior -->
  <ellipse cx="32" cy="11.5" rx="13.5" ry="4.5" fill="url(#orcaMouthWall)" stroke="#FFB74D" stroke-width="1.1"/>
  <ellipse cx="32" cy="11.6" rx="10.1" ry="3.05" fill="url(#orcaMouthCavity)" stroke="#FFF3E0" stroke-width="0.65" stroke-opacity="0.65"/>
  <!-- Inner Cavity Spiral Depth Hint -->
  <path d="M25.5 10.2 C26.8 11.8 28.8 13.1 31.2 14.3 M32.8 9.0 C34.2 10.9 36.2 12.5 38.4 13.8"
        stroke="#FFE082" stroke-width="0.9" stroke-linecap="round" stroke-opacity="0.45"/>
</svg>
"""


# ---------------------------------------------------------------------------
# Environment, Host Inspection & In-Process Win32 `WM_COPYDATA` IPC Helpers
# ---------------------------------------------------------------------------


def _is_native_orca_host() -> bool:
    """Return True only when running inside the real C++ pybind11 OrcaSlicer host."""
    base_cls = getattr(orca, "base", None)
    return base_cls is not None and type(base_cls).__name__ == "pybind11_type"


def _is_mock_callable(obj: Any) -> bool:
    """Detect unittest.mock objects without importing unittest.mock eagerly."""
    cls_mod = getattr(type(obj), "__module__", "")
    return cls_mod.startswith("unittest.mock")


def _orca_os_default_data_dir() -> Path:
    """Resolve OrcaSlicer's default `data_dir()` across Windows, macOS, and Linux."""
    if sys.platform == "win32":
        appdata = os.environ.get("APPDATA", "").strip()
        if appdata:
            return Path(appdata) / "OrcaSlicer"
        return Path.home() / "AppData" / "Roaming" / "OrcaSlicer"
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "OrcaSlicer"
    xdg_cfg = os.environ.get("XDG_CONFIG_HOME", "").strip()
    if xdg_cfg:
        return Path(xdg_cfg) / "OrcaSlicer"
    return Path.home() / ".config" / "OrcaSlicer"


def _orca_data_dir() -> Path:
    """Resolve OrcaSlicer's active `data_dir()`, honoring custom/portable `--datadir` or Flatpak
    installations whenever `__file__` resides inside an `orca_plugins` directory tree on the host OS.
    """
    platform_matches_host = (sys.platform == "win32") == (os.name == "nt")
    if platform_matches_host:
        try:
            here = Path(__file__).resolve()
            for parent in here.parents:
                if parent.name == "orca_plugins" and parent.parent != parent:
                    return parent.parent
        except Exception:
            pass
    return _orca_os_default_data_dir()


def _default_installed_plugin_dir() -> Path:
    return _orca_data_dir() / "orca_plugins" / PLUGIN_SLUG


def _default_plugin_data_dir() -> Path:
    return _orca_data_dir() / "orca_plugins" / "plugin_data" / PLUGIN_SLUG


def _resolve_storage_dir(*, in_callback: bool = True) -> Path:
    """Resolve current plugin storage folder safely (`orca.host.plugin.storage()` inside callbacks)."""
    # 1. Inside capability callbacks, query canonical `orca.host.plugin.storage()` first
    if in_callback:
        host_plugin = getattr(getattr(orca, "host", None), "plugin", None)
        top_plugin = getattr(orca, "plugin", None)
        holders = [host_plugin]
        if isinstance(top_plugin, types.ModuleType):
            holders.append(top_plugin)
        for holder in holders:
            storage_fn = getattr(holder, "storage", None)
            if callable(storage_fn):
                try:
                    raw = storage_fn()
                    if isinstance(raw, (str, os.PathLike)) and str(raw).strip():
                        return Path(raw)
                except Exception:
                    pass

    # 2. In native OrcaSlicer, prefer `plugin_data/orca_vase_generator`
    if _is_native_orca_host():
        data_dir = _default_plugin_data_dir()
        try:
            data_dir.mkdir(parents=True, exist_ok=True)
            return data_dir
        except Exception:
            pass

    # 3. Fallback to __file__ parent if available
    try:
        here = Path(__file__).resolve().parent
        if here.exists():
            return here
    except Exception:
        pass

    return _default_installed_plugin_dir()


def _format_other_instance_payload(file_paths: Sequence[str | Path]) -> str:
    """Format Win32 `WM_COPYDATA` payload matching `OrcaSlicer.dll` `unescape_strings_cstyle`.

    Produces `"orca-slicer.exe";"<resolved_path_1>";...` where every token escapes
    `\\` -> `\\\\`, `"` -> `\\"`, `\\r` -> `\\r`, `\\n` -> `\\n`, wrapped in double quotes and
    joined by `;` with NO trailing `;` (`OtherInstanceMessageHandler::handle_message` skips `args[0]`).
    """
    resolved_files = [str(Path(p).resolve()) for p in file_paths if str(p).strip()]
    if not resolved_files:
        raise ValueError("file_paths must contain at least one model path")

    tokens = ["orca-slicer.exe", *resolved_files]
    escaped: list[str] = []
    for tok in tokens:
        s = (
            tok.replace("\\", "\\\\")
            .replace('"', '\\"')
            .replace("\r", "\\r")
            .replace("\n", "\\n")
        )
        escaped.append(f'"{s}"')
    return ";".join(escaped)


def _find_orca_mainframe_hwnd(target_pid: int | None = None) -> int | None:
    """Locate OrcaSlicer's `MainFrame` `wxWindowNR` `HWND` in `target_pid` (`os.getpid()` by default).

    Prefers `wxWindowNR` windows marked with OrcaSlicer's `Instance_Hash_Minor` or
    `Instance_Hash_Major` properties, falling back to a visible top-level `wxWindowNR` of that PID.
    """
    if sys.platform != "win32":
        return None

    from ctypes import wintypes

    pid = int(target_pid) if target_pid is not None else os.getpid()
    user32 = ctypes.windll.user32

    WNDENUMPROC = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HWND, wintypes.LPARAM)

    enum_windows = user32.EnumWindows
    if not _is_mock_callable(enum_windows):
        enum_windows.argtypes = [WNDENUMPROC, wintypes.LPARAM]
        enum_windows.restype = wintypes.BOOL

    get_pid = user32.GetWindowThreadProcessId
    if not _is_mock_callable(get_pid):
        get_pid.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.DWORD)]
        get_pid.restype = wintypes.DWORD

    get_class = user32.GetClassNameW
    if not _is_mock_callable(get_class):
        get_class.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
        get_class.restype = ctypes.c_int

    get_prop = user32.GetPropW
    if not _is_mock_callable(get_prop):
        get_prop.argtypes = [wintypes.HWND, wintypes.LPCWSTR]
        get_prop.restype = wintypes.HANDLE

    is_visible = user32.IsWindowVisible
    if not _is_mock_callable(is_visible):
        is_visible.argtypes = [wintypes.HWND]
        is_visible.restype = wintypes.BOOL

    get_parent = user32.GetParent
    if not _is_mock_callable(get_parent):
        get_parent.argtypes = [wintypes.HWND]
        get_parent.restype = wintypes.HWND

    hash_visible: list[int] = []
    hash_any: list[int] = []
    fallback_visible: list[int] = []

    def _enum_cb(hwnd: int, _lparam: int) -> bool:
        if not hwnd:
            return True
        win_pid = wintypes.DWORD(0)
        get_pid(hwnd, ctypes.byref(win_pid))
        if int(win_pid.value) != pid:
            return True

        cls_buf = ctypes.create_unicode_buffer(64)
        cls_len = get_class(hwnd, cls_buf, 64)
        if cls_len <= 0 or cls_buf.value != "wxWindowNR":
            return True

        minor = get_prop(hwnd, "Instance_Hash_Minor")
        major = get_prop(hwnd, "Instance_Hash_Major")
        vis = bool(is_visible(hwnd))
        hwnd_int = int(hwnd)

        if bool(minor) or bool(major):
            if vis:
                hash_visible.append(hwnd_int)
            else:
                hash_any.append(hwnd_int)
        elif vis and not get_parent(hwnd):
            fallback_visible.append(hwnd_int)
        return True

    cb_ref = WNDENUMPROC(_enum_cb)
    enum_windows(cb_ref, 0)

    if hash_visible:
        return hash_visible[0]
    if hash_any:
        return hash_any[0]
    if fallback_visible:
        return fallback_visible[0]
    return None


class _COPYDATASTRUCT(ctypes.Structure):
    _fields_ = [
        ("dwData", ctypes.c_size_t),
        ("cbData", ctypes.c_uint32),
        ("lpData", ctypes.c_void_p),
    ]


def _dispatch_copydata_to_hwnd(
    hwnd: int,
    payload_str: str,
    timeout_ms: int = 5000,
) -> tuple[bool, str]:
    """Send UTF-16LE `WM_COPYDATA` (`dwData = 1`) to `hwnd` via `SendMessageTimeoutW` (`0x0002`)."""
    if not hwnd or int(hwnd) <= 0:
        return (False, "OrcaSlicer MainFrame HWND not found")
    if not payload_str:
        return (False, "Empty WM_COPYDATA payload")
    if sys.platform != "win32":
        return (False, "WM_COPYDATA requires win32")

    from ctypes import wintypes

    wchar_buf = ctypes.create_unicode_buffer(payload_str)
    cds = _COPYDATASTRUCT(
        dwData=ORCA_OTHER_INSTANCE_DWDATA,
        cbData=ctypes.sizeof(wchar_buf),
        lpData=ctypes.cast(wchar_buf, ctypes.c_void_p),
    )
    result = ctypes.c_size_t(0)

    user32 = ctypes.windll.user32
    send_msg = user32.SendMessageTimeoutW
    if not _is_mock_callable(send_msg):
        send_msg.argtypes = [
            wintypes.HWND,
            wintypes.UINT,
            wintypes.WPARAM,
            ctypes.c_void_p,
            wintypes.UINT,
            wintypes.UINT,
            ctypes.POINTER(ctypes.c_size_t),
        ]
        send_msg.restype = ctypes.c_size_t

    ret = send_msg(
        int(hwnd),
        WM_COPYDATA,
        0,
        ctypes.byref(cds),
        SMTO_ABORTIFHUNG,
        max(100, int(timeout_ms)),
        ctypes.byref(result),
    )
    if not ret:
        err = ctypes.windll.kernel32.GetLastError()
        return (False, f"SendMessageTimeoutW failed (GetLastError={err})")
    return (True, "ok")


def _dispatch_non_win32_plater_open(file_paths: Sequence[str | Path]) -> tuple[bool, str]:
    """Graceful macOS / Linux Plater open fallback when running outside Win32 (`WM_COPYDATA`)."""
    resolved = [str(Path(p).resolve()) for p in file_paths if str(p).strip()]
    if not resolved:
        return (False, "No model files to open")
    if not _is_native_orca_host():
        return (False, f"WM_COPYDATA requires win32 (platform={sys.platform})")
    try:
        import subprocess

        if sys.platform == "darwin":
            subprocess.Popen(
                ["open", "-a", "OrcaSlicer", *resolved],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return (True, "darwin_open_ok")
        # Linux / POSIX: try sibling `orca-slicer` binary with `--single-instance`, else `xdg-open`
        exe_dir = Path(sys.executable).resolve().parent
        for cand_bin in (exe_dir / "orca-slicer", exe_dir.parent / "orca-slicer", exe_dir.parent / "bin" / "orca-slicer"):
            if cand_bin.is_file():
                subprocess.Popen(
                    [str(cand_bin), "--single-instance", *resolved],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                )
                return (True, "linux_single_instance_ok")
        subprocess.Popen(
            ["xdg-open", resolved[0]],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return (True, "xdg_open_ok")
    except Exception as exc:
        return (False, f"Non-win32 Plater open fallback skipped: {exc}")


def _slugify_filename(name: str, fallback: str = "vaso") -> str:
    cleaned = re.sub(r"[^\w\-. ]+", "", str(name or "").strip(), flags=re.ASCII)
    cleaned = re.sub(r"\s+", "_", cleaned).strip("._-")
    if not cleaned:
        return fallback
    return cleaned[:64]


def _extract_first_float(val: Any, default: float) -> float:
    if val is None:
        return default
    if isinstance(val, (int, float)) and not isinstance(val, bool):
        f = float(val)
        return f if f == f else default
    if isinstance(val, (list, tuple)):
        for item in val:
            res = _extract_first_float(item, float("nan"))
            if res == res:
                return res
        return default
    s = str(val).strip()
    if not s:
        return default
    m = re.search(r"[-+]?\d*\.?\d+", s)
    if not m:
        return default
    try:
        return float(m.group(0))
    except ValueError:
        return default


def _parse_bed_geometry(
    raw: Any,
    default_x: float = 220.0,
    default_y: float = 220.0,
) -> dict[str, Any]:
    """Parse OrcaSlicer `printable_area` / `bed_shape` polygon into bed dimensions and shape.

    Supports:
    - `['0x0', '220x0', '220x220', '0x220']`
    - `'0x0,220x0,220x220,0x220'` or semicolon-separated strings
    - `[[0, 0], [220, 0], [220, 220], [0, 220]]` or numpy arrays
    - `orca.host.Point` / `Pointf` objects exposing `.x` / `.y` or dicts `{'x': ..., 'y': ...}`
    - Circular / delta beds with `> 6` polygon vertices around origin or bed center
    """
    fallback = {
        "bed_x": float(default_x),
        "bed_y": float(default_y),
        "bed_shape": "rectangular",
        "bed_center": [round(float(default_x) * 0.5, 2), round(float(default_y) * 0.5, 2)],
    }
    if raw is None:
        return fallback

    xs: list[float] = []
    ys: list[float] = []

    tokens: list[Any]
    if isinstance(raw, str):
        s = raw.strip()
        if not s:
            return fallback
        if s.startswith("["):
            try:
                parsed = json.loads(s)
                tokens = parsed if isinstance(parsed, list) else [s]
            except Exception:
                tokens = re.split(r"[;,]+", s)
        else:
            tokens = re.split(r"[;,]+", s)
    elif isinstance(raw, Sequence) and not isinstance(raw, (bytes, bytearray)):
        tokens = list(raw)
    elif hasattr(raw, "__iter__"):
        try:
            tokens = list(raw)
        except Exception:
            return fallback
    else:
        return fallback

    for tok in tokens:
        if tok is None:
            continue
        if isinstance(tok, str):
            m = re.search(r"([-+]?\d*\.?\d+)\s*[xX:,]\s*([-+]?\d*\.?\d+)", tok.strip())
            if m:
                try:
                    xs.append(float(m.group(1)))
                    ys.append(float(m.group(2)))
                except ValueError:
                    continue
        elif isinstance(tok, dict):
            if "x" in tok and "y" in tok:
                try:
                    xs.append(float(tok["x"]))
                    ys.append(float(tok["y"]))
                except (TypeError, ValueError):
                    continue
        elif hasattr(tok, "x") and hasattr(tok, "y"):
            try:
                xv = tok.x() if callable(tok.x) else tok.x
                yv = tok.y() if callable(tok.y) else tok.y
                xs.append(float(xv))
                ys.append(float(yv))
            except Exception:
                continue
        elif hasattr(tok, "__len__") and hasattr(tok, "__getitem__"):
            try:
                if len(tok) >= 2:
                    xs.append(float(tok[0]))
                    ys.append(float(tok[1]))
            except Exception:
                continue

    if len(xs) >= 2 and len(ys) >= 2:
        min_x, max_x = min(xs), max(xs)
        min_y, max_y = min(ys), max(ys)
        dx = max_x - min_x
        dy = max_y - min_y
        cx = 0.5 * (min_x + max_x)
        cy = 0.5 * (min_y + max_y)

        if dx >= 30.0 and dy >= 30.0:
            if len(xs) > 6:
                mean_x = sum(xs) / len(xs)
                mean_y = sum(ys) / len(ys)
                best_cx, best_cy = cx, cy
                best_radii = [math.hypot(x - cx, y - cy) for x, y in zip(xs, ys)]
                mean_radii = [math.hypot(x - mean_x, y - mean_y) for x, y in zip(xs, ys)]
                if (max(mean_radii) - min(mean_radii)) < (max(best_radii) - min(best_radii)):
                    best_cx, best_cy = mean_x, mean_y
                    best_radii = mean_radii

                r_max = max(best_radii)
                r_min = min(best_radii)
                if r_max >= 15.0 and (r_max - r_min) / r_max <= 0.12:
                    r_avg = sum(best_radii) / len(best_radii)
                    diam = round(2.0 * r_avg, 2)
                    if abs(diam - round(diam)) < 0.08:
                        diam = float(round(diam))
                    return {
                        "bed_x": float(diam),
                        "bed_y": float(diam),
                        "bed_shape": "circular",
                        "bed_center": [round(best_cx, 2), round(best_cy, 2)],
                    }

            bx = round(dx, 2)
            by = round(dy, 2)
            return {
                "bed_x": float(bx),
                "bed_y": float(by),
                "bed_shape": "rectangular",
                "bed_center": [round(cx, 2), round(cy, 2)],
            }

    return fallback


def _parse_printable_area(raw: Any, default_x: float = 220.0, default_y: float = 220.0) -> tuple[float, float]:
    """Parse OrcaSlicer `printable_area` into `(bed_x_mm, bed_y_mm)`."""
    geom = _parse_bed_geometry(raw, default_x=default_x, default_y=default_y)
    return (float(geom["bed_x"]), float(geom["bed_y"]))


def _parse_line_width(raw: Any, nozzle_mm: float, fallback_raw: Any = None) -> float:
    """Parse OrcaSlicer line width (`'0.42'`, `'105%'`, `'0'`, `['110%']`) relative to `nozzle_mm`."""
    default_lw = round(max(0.15, min(3.0, float(nozzle_mm) * 1.05)), 3)

    def _parse_single(candidate: Any) -> float | None:
        if candidate is None or isinstance(candidate, bool):
            return None
        if isinstance(candidate, (list, tuple)):
            return _parse_single(candidate[0] if candidate else None)
        s = str(candidate).strip()
        if not s:
            return None
        if s.endswith("%"):
            pct = _extract_first_float(s[:-1], 0.0)
            if pct > 10.0:
                return round(max(0.15, min(3.0, float(nozzle_mm) * (pct / 100.0))), 3)
            return None
        val = _extract_first_float(s, 0.0)
        if val <= 0.05:
            return None
        return round(max(0.15, min(3.0, val)), 3)

    parsed = _parse_single(raw)
    if parsed is not None:
        return parsed
    if fallback_raw is not None:
        parsed_fb = _parse_single(fallback_raw)
        if parsed_fb is not None:
            return parsed_fb
    return default_lw


def _resolve_attr_or_call(obj: Any, attr_name: str) -> Any:
    """Read an attribute on a pybind11/mock object whether exposed as a property or 0-arg method."""
    if obj is None:
        return None
    try:
        val = getattr(obj, attr_name, None)
    except Exception:
        return None
    if val is None:
        return None
    if callable(val):
        try:
            return val()
        except Exception:
            return None
    return val


def _extract_preset_name(obj: Any, fallback: str = "") -> str:
    if obj is None:
        return fallback
    if isinstance(obj, str):
        return obj.strip() or fallback
    if isinstance(obj, (list, tuple)):
        for item in obj:
            got = _extract_preset_name(item, "")
            if got:
                return got
        return fallback
    if isinstance(obj, dict):
        for k in ("name", "preset_name", "printer_name", "id"):
            v = obj.get(k)
            if isinstance(v, str) and v.strip():
                return v.strip()
        return fallback
    for attr in ("name", "preset_name", "selected_preset_name"):
        val = _resolve_attr_or_call(obj, attr)
        if isinstance(val, str) and val.strip():
            return val.strip()
    return fallback


def _preset_get_value(preset_obj: Any, key: str) -> Any:
    """Read `config_value(key)` directly from an `orca.host.Preset` instance if available."""
    if preset_obj is None or isinstance(preset_obj, (str, bytes, dict, list, tuple)):
        return None
    for method_name in ("config_value", "full_config_value", "get"):
        fn = getattr(preset_obj, method_name, None)
        if callable(fn):
            try:
                val = fn(key)
                if val is not None and val != "" and val != []:
                    return val
            except Exception:
                continue
    return None


def _bundle_get_value(bundle: Any, key: str, preset_obj: Any = None) -> Any:
    from_preset = _preset_get_value(preset_obj, key)
    if from_preset is not None:
        return from_preset
    if bundle is None:
        return None
    for method_name in ("full_config_value", "config_value", "get"):
        fn = getattr(bundle, method_name, None)
        if callable(fn):
            try:
                val = fn(key)
                if val is not None and val != "" and val != []:
                    return val
            except Exception:
                continue
    return None


def _detect_language(app_info: dict[str, Any]) -> str:
    raw = app_info.get("language") or app_info.get("lang")
    if raw:
        return normalize_language(raw)
    try:
        detected = locale.getlocale()[0]
        if detected:
            return normalize_language(detected)
    except Exception:
        pass
    return "pt"


def _detect_theme(app_info: dict[str, Any]) -> str:
    theme_raw = str(app_info.get("theme") or app_info.get("color_mode") or "").strip().lower()
    if theme_raw == "light":
        return "light"
    if theme_raw == "dark":
        return "dark"
    if app_info.get("dark_mode") is False:
        return "light"
    return "dark"


def _make_execution_result_success(message: str) -> Any:
    exec_cls = getattr(orca, "ExecutionResult", None)
    if exec_cls is not None:
        success_fn = getattr(exec_cls, "success", None)
        if callable(success_fn):
            try:
                return success_fn(message)
            except TypeError:
                return success_fn(message, "")
        try:
            ok_code = getattr(getattr(orca, "PluginResult", None), "Success", 0)
            return exec_cls(ok_code, message, "")
        except Exception:
            pass
    return {"status": "Success", "message": message}


# ---------------------------------------------------------------------------
# Shared Studio Session & Message Router
# ---------------------------------------------------------------------------


class VaseStudioController:
    """Coordinates live host reading, mesh generation, exports, and Plater IPC."""

    def __init__(self) -> None:
        self._lock = threading.RLock()
        self._current_params: dict[str, Any] = normalize_params(DEFAULT_PARAMS)
        self._listeners: dict[str, Callable[[dict[str, Any]], None]] = {}
        self._manual_language: str | None = None
        self._language_loaded = False
        self._language_revision = 0
        self._last_language_requests: dict[str, int] = {}
        self._last_plater_worker: threading.Thread | None = None
        self._last_plater_outcome: dict[str, Any] = {}

    def _load_language_preferences(self) -> None:
        # Storage is callback-only in Orca: never consult it while importing or
        # registering capabilities. The first context read is a UI callback.
        with self._lock:
            if self._language_loaded:
                return
            self._language_loaded = True
            try:
                prefs = json.loads((_resolve_storage_dir() / "ui_preferences.json").read_text(encoding="utf8"))
                if isinstance(prefs, dict) and prefs.get("language"):
                    self._manual_language = normalize_language(prefs["language"])
            except (OSError, ValueError, TypeError):
                pass

    @property
    def current_params(self) -> dict[str, Any]:
        with self._lock:
            return copy.deepcopy(self._current_params)

    def set_current_params(self, raw: dict[str, Any] | None) -> dict[str, Any]:
        norm = normalize_params(raw)
        with self._lock:
            self._current_params = norm
            return copy.deepcopy(norm)

    def get_presets_dir(self) -> Path:
        base = _resolve_storage_dir()
        target = base / "presets"
        try:
            target.mkdir(parents=True, exist_ok=True)
            return target
        except Exception:
            return base

    def get_export_dir(self) -> Path:
        base = _resolve_storage_dir()
        target = base / "exports"
        try:
            target.mkdir(parents=True, exist_ok=True)
            return target
        except Exception:
            fallback = Path.home() / "Documents" / "OrcaVaseStudio"
            try:
                fallback.mkdir(parents=True, exist_ok=True)
                return fallback
            except Exception:
                return base

    def read_host_context(self) -> dict[str, Any]:
        """Defensively inspect `orca.host.app_info()`, `orca.host.app_language()`, and `orca.host.preset_bundle()`."""
        self._load_language_preferences()
        app_info: dict[str, Any] = {}
        host = getattr(orca, "host", None)
        if host is not None:
            app_info_fn = getattr(host, "app_info", None)
            if callable(app_info_fn):
                try:
                    info = app_info_fn()
                    if isinstance(info, dict):
                        app_info = dict(info)
                except Exception:
                    app_info = {}

            # Official Wiki API (`orca.host.app_language()` -> e.g. "en_US", "pt_BR")
            if not str(app_info.get("language") or app_info.get("lang") or "").strip():
                app_lang_fn = getattr(host, "app_language", None)
                if callable(app_lang_fn):
                    try:
                        lang_val = app_lang_fn()
                        if isinstance(lang_val, str) and lang_val.strip():
                            app_info["language"] = lang_val.strip()
                    except Exception:
                        pass

        lang = self._manual_language or _detect_language(app_info)
        theme = _detect_theme(app_info)
        theme_explicit = any(k in app_info for k in ("theme", "color_mode", "dark_mode"))
        orca_version = str(app_info.get("version") or "2.5.1")

        bundle = _resolve_attr_or_call(host, "preset_bundle") if host is not None else None

        printer_name = ""
        process_name = "0.20mm Standard"
        filament_name = "Generic PLA"

        active_printer_preset: Any = None
        active_process_preset: Any = None

        if bundle is not None:
            # 1. Inspect `bundle.printers` (`PresetCollection` on OrcaSlicer.dll v2.5.1)
            printers_col = _resolve_attr_or_call(bundle, "printers")
            if printers_col is not None:
                for attr in ("edited_preset", "get_edited_preset", "selected_preset", "get_selected_preset"):
                    cand = _resolve_attr_or_call(printers_col, attr)
                    if cand is not None:
                        if active_printer_preset is None:
                            active_printer_preset = cand
                        got = _extract_preset_name(cand, "")
                        if got:
                            printer_name = got
                            break
                if not printer_name:
                    for attr in ("selected_preset_name", "get_selected_preset_name"):
                        got = _extract_preset_name(_resolve_attr_or_call(printers_col, attr), "")
                        if got:
                            printer_name = got
                            break

            # 2. Inspect `bundle.current_printer_preset` (property or 0-arg method)
            cur_pr = _resolve_attr_or_call(bundle, "current_printer_preset")
            if cur_pr is not None:
                if active_printer_preset is None:
                    active_printer_preset = cur_pr
                if not printer_name:
                    printer_name = _extract_preset_name(cur_pr, "")

            # 3. Inspect `bundle.prints` (`PresetCollection`) & `current_process_preset` / `current_print_preset`
            prints_col = _resolve_attr_or_call(bundle, "prints")
            if prints_col is not None:
                for attr in ("edited_preset", "get_edited_preset", "selected_preset", "get_selected_preset"):
                    cand = _resolve_attr_or_call(prints_col, attr)
                    if cand is not None:
                        if active_process_preset is None:
                            active_process_preset = cand
                        got = _extract_preset_name(cand, "")
                        if got:
                            process_name = got
                            break

            for m in ("current_process_preset", "current_print_preset"):
                cand = _resolve_attr_or_call(bundle, m)
                if cand is not None:
                    if active_process_preset is None:
                        active_process_preset = cand
                    got = _extract_preset_name(cand, "")
                    if got:
                        process_name = got
                        break

            # 4. Inspect filament presets (`current_filament_preset_names`, `current_filament_presets`, `filaments`)
            got_fil = ""
            for m in ("current_filament_preset_names", "current_filament_presets"):
                fils = _resolve_attr_or_call(bundle, m)
                if isinstance(fils, (list, tuple)) and fils:
                    got_fil = _extract_preset_name(fils[0], "")
                    if got_fil:
                        filament_name = got_fil
                        break
            if not got_fil:
                fil_col = _resolve_attr_or_call(bundle, "filaments")
                if fil_col is not None:
                    for attr in ("edited_preset", "get_edited_preset", "selected_preset", "get_selected_preset"):
                        got_fil = _extract_preset_name(_resolve_attr_or_call(fil_col, attr), "")
                        if got_fil:
                            filament_name = got_fil
                            break

            # 5. Fallback preset IDs from resolved config keys
            if not printer_name:
                for key_id in ("printer_settings_id", "printer_model"):
                    p_id = _bundle_get_value(bundle, key_id, active_printer_preset)
                    got = _extract_preset_name(p_id, "")
                    if got:
                        printer_name = got
                        break

            if process_name == "0.20mm Standard":
                pr_id = _bundle_get_value(bundle, "print_settings_id", active_process_preset)
                got_pr = _extract_preset_name(pr_id, "")
                if got_pr:
                    process_name = got_pr

        # Optional fallback to `orca.host.selected_printer` if bundle had no printer name
        if not printer_name and host is not None:
            sel_pr = _resolve_attr_or_call(host, "selected_printer")
            printer_name = _extract_preset_name(sel_pr, "")

        if not printer_name:
            printer_name = "Default Printer"

        raw_area = _bundle_get_value(bundle, "printable_area", active_printer_preset)
        if raw_area is None or raw_area == "" or raw_area == []:
            raw_area = _bundle_get_value(bundle, "bed_shape", active_printer_preset)

        bed_geom = _parse_bed_geometry(raw_area, default_x=220.0, default_y=220.0)
        bed_x = float(bed_geom["bed_x"])
        bed_y = float(bed_geom["bed_y"])
        bed_shape = str(bed_geom["bed_shape"])
        bed_center = list(bed_geom["bed_center"])

        max_z = max(
            50.0,
            min(
                1000.0,
                _extract_first_float(
                    _bundle_get_value(bundle, "printable_height", active_printer_preset),
                    250.0,
                ),
            ),
        )
        nozzle_mm = max(
            0.15,
            min(
                2.0,
                _extract_first_float(
                    _bundle_get_value(bundle, "nozzle_diameter", active_printer_preset),
                    0.4,
                ),
            ),
        )
        layer_height_mm = max(
            0.04,
            min(
                1.2,
                _extract_first_float(
                    _bundle_get_value(bundle, "layer_height", active_process_preset),
                    0.2,
                ),
            ),
        )
        line_width_mm = _parse_line_width(
            _bundle_get_value(bundle, "outer_wall_line_width", active_process_preset),
            nozzle_mm=nozzle_mm,
            fallback_raw=_bundle_get_value(bundle, "line_width", active_process_preset),
        )
        top_shell_layers = int(
            round(
                _extract_first_float(
                    _bundle_get_value(bundle, "top_shell_layers", active_process_preset),
                    4.0,
                )
            )
        )
        raw_infill = _bundle_get_value(bundle, "sparse_infill_density", active_process_preset)
        if isinstance(raw_infill, (list, tuple)):
            raw_infill = raw_infill[0] if raw_infill else "15%"
        sparse_infill_density = str(raw_infill if raw_infill is not None else "15%").strip() or "15%"

        return {
            "lang": lang,
            "theme": theme,
            "theme_explicit": theme_explicit,
            "orca_version": orca_version,
            "printer_name": printer_name,
            "process_name": process_name,
            "filament_name": filament_name,
            "bed_x": float(bed_x),
            "bed_y": float(bed_y),
            "bed_shape": bed_shape,
            "bed_center": bed_center,
            "max_z": float(max_z),
            "nozzle_mm": float(nozzle_mm),
            "layer_height_mm": float(layer_height_mm),
            "line_width_mm": float(line_width_mm),
            "top_shell_layers": top_shell_layers,
            "sparse_infill_density": sparse_infill_density,
        }

    def read_full_host_config_snapshot(self, host_ctx: dict[str, Any] | None = None) -> dict[str, Any]:
        """Collect full resolved `project_settings` snapshot from `preset_bundle()` for `.3mf` export."""
        ctx = dict(host_ctx) if host_ctx is not None else self.read_host_context()
        project_settings: dict[str, Any] = {}

        host = getattr(orca, "host", None)
        bundle = None
        if host is not None:
            bundle_fn = getattr(host, "preset_bundle", None)
            if callable(bundle_fn):
                try:
                    bundle = bundle_fn()
                except Exception:
                    bundle = None

        if bundle is not None:
            keys_fn = getattr(bundle, "full_config_keys", None)
            val_fn = getattr(bundle, "full_config_value", None) or getattr(bundle, "config_value", None)
            if callable(keys_fn) and callable(val_fn):
                try:
                    keys = keys_fn()
                    if isinstance(keys, (list, tuple, set)):
                        for k in keys:
                            ks = str(k)
                            if not ks:
                                continue
                            try:
                                v = val_fn(ks)
                                if v is not None:
                                    project_settings[ks] = v
                            except Exception:
                                continue
                except Exception:
                    pass

        ctx["project_settings"] = project_settings
        return ctx

    def build_printer_payload(self, host_ctx: dict[str, Any] | None = None) -> dict[str, Any]:
        """Construct the UI-facing `printer` metadata dictionary from `host_ctx`."""
        ctx = host_ctx if isinstance(host_ctx, dict) else self.read_host_context()
        return {
            "name": ctx["printer_name"],
            "process_name": ctx["process_name"],
            "filament_name": ctx["filament_name"],
            "orca_version": ctx["orca_version"],
            "bed_x": ctx["bed_x"],
            "bed_y": ctx["bed_y"],
            "bed_shape": ctx.get("bed_shape", "rectangular"),
            "bed_center": ctx.get("bed_center", [round(ctx["bed_x"] * 0.5, 2), round(ctx["bed_y"] * 0.5, 2)]),
            "max_z": ctx["max_z"],
            "nozzle_mm": ctx["nozzle_mm"],
            "layer_height_mm": ctx["layer_height_mm"],
            "line_width_mm": ctx["line_width_mm"],
        }

    def build_initial_context(self, mode: str = "page") -> dict[str, Any]:
        host_ctx = self.read_host_context()
        presets_dir = self.get_presets_dir()
        export_dir = self.get_export_dir()
        params = self.current_params
        return {
            "mode": mode,
            "lang": host_ctx["lang"],
            "language_override": self._manual_language is not None,
            "language_revision": self._language_revision,
            "theme": host_ctx["theme"],
            "theme_explicit": bool(host_ctx.get("theme_explicit", False)),
            "printer": self.build_printer_payload(host_ctx),
            "builtin_presets": BUILTIN_PRESETS,
            "user_presets": load_user_presets(presets_dir),
            "params": params,
            "export_dir": str(export_dir),
        }

    def _prepare_effective_vase_params(
        self,
        params: dict[str, Any],
        *,
        is_stl_export: bool,
        include_saucer: bool,
    ) -> dict[str, Any]:
        """Ensure `.STL` exports (when `stl_always_open_hollow` is True) and Vase+Saucer combos
        never generate a sealed top-capped Spiral Vase solid block.
        """
        effective = copy.deepcopy(params)
        if str(effective.get("print_mode", "shelled_hollow")) == "spiral_vase":
            force_open_hollow = bool(include_saucer) or (
                bool(is_stl_export) and bool(effective.get("stl_always_open_hollow", True))
            )
            if force_open_hollow:
                effective["print_mode"] = "shelled_hollow"
                effective["wall_thickness_mm"] = max(
                    0.8,
                    float(effective.get("wall_thickness_mm", 2.4)),
                )
                effective["bottom_thickness_mm"] = max(
                    1.0,
                    float(effective.get("bottom_thickness_mm", 3.2)),
                )
        return effective

    def _compute_process_preset_updates(
        self,
        params: dict[str, Any],
        host_ctx: dict[str, Any],
        include_saucer: bool,
    ) -> dict[str, str]:
        """Build key/value strings for `orca.host.preset.process.begin_update()`."""
        print_mode = str(params.get("print_mode", "shelled_hollow"))
        use_spiral = (print_mode == "spiral_vase") and (not include_saucer)

        if use_spiral:
            smooth = bool(params.get("spiral_smooth", True))
            bottom_layers = max(2, min(15, int(params.get("spiral_bottom_layers", 5))))
            spiral_lw = max(0.40, min(1.20, float(params.get("spiral_line_width_mm", 0.65))))
            return {
                "spiral_mode": "1",
                "spiral_mode_smooth": "1" if smooth else "0",
                "wall_loops": "1",
                "top_shell_layers": "0",
                "sparse_infill_density": "0%",
                "bottom_shell_layers": str(bottom_layers),
                "outer_wall_line_width": f"{spiral_lw:.2f}",
            }

        # Shelled hollow mode OR multi-object plate (vase + saucer)
        lw = max(0.25, float(host_ctx.get("line_width_mm", 0.42)))
        lh = max(0.08, float(host_ctx.get("layer_height_mm", 0.20)))

        wall_mm = max(0.8, float(params.get("wall_thickness_mm", 2.4)))
        bot_mm = max(1.0, float(params.get("bottom_thickness_mm", 3.2)))
        wall_loops = max(2, min(15, int(round(wall_mm / (2.0 * lw)))))
        bottom_layers = max(3, min(125, int(round(bot_mm / lh))))

        updates: dict[str, str] = {
            "spiral_mode": "0",
            "spiral_mode_smooth": "0",
            "wall_loops": str(wall_loops),
            "bottom_shell_layers": str(bottom_layers),
        }
        if int(host_ctx.get("top_shell_layers", 4)) <= 0:
            updates["top_shell_layers"] = "4"
        if str(host_ctx.get("sparse_infill_density", "15%")).strip() in ("", "0", "0%"):
            updates["sparse_infill_density"] = "15%"
        return updates

    def _apply_process_presets(self, updates: dict[str, str]) -> dict[str, Any]:
        """Apply process preset changes on the calling background worker thread.

        NEVER call `orca.host.preset.process.begin_update()` on the wxWidgets UI thread!
        """
        outcome: dict[str, Any] = {"applied": False, "error": None}
        if not updates:
            return outcome
        try:
            host = getattr(orca, "host", None)
            preset_ns = getattr(host, "preset", None) if host is not None else None
            process_ed = getattr(preset_ns, "process", None) if preset_ns is not None else None
            begin_fn = getattr(process_ed, "begin_update", None) if process_ed is not None else None
            if not callable(begin_fn):
                return outcome

            tx = begin_fn()
            if tx is None:
                return outcome

            staged_any = False
            for key, val in updates.items():
                try:
                    tx.set(str(key), str(val))
                    staged_any = True
                except Exception:
                    continue

            if staged_any:
                commit_fn = getattr(tx, "commit", None)
                if callable(commit_fn):
                    commit_fn()
                outcome["applied"] = True
        except Exception as exc:
            outcome["error"] = str(exc)
        return outcome

    def _apply_process_presets_async(
        self,
        updates: dict[str, str],
        delay_sec: float = 0.0,
    ) -> tuple[threading.Thread, dict[str, Any]]:
        """Apply process preset changes strictly on a background daemon thread."""
        outcome: dict[str, Any] = {"applied": False, "error": None}

        def _worker() -> None:
            if delay_sec > 0.0:
                time.sleep(delay_sec)
            res = self._apply_process_presets(updates)
            outcome.update(res)

        thread = threading.Thread(
            target=_worker,
            name="OrcaVaseStudio-PresetUpdater",
            daemon=True,
        )
        thread.start()
        return thread, outcome

    def _write_stl_resilient(self, directory: Path, stem: str, mesh: Any, header: str) -> Path:
        target = directory / f"{stem}.stl"
        try:
            return Path(write_binary_stl(target, mesh, header_name=header))
        except PermissionError:
            alt = directory / f"{stem}_{int(time.time() * 1000)}.stl"
            return Path(write_binary_stl(alt, mesh, header_name=header))

    def _notify_host_toast(
        self,
        text: str,
        level_name: str = "RegularNotificationLevel",
    ) -> None:
        host = getattr(orca, "host", None)
        ui = getattr(host, "ui", None) if host is not None else None
        push_fn = getattr(ui, "push_notification", None) if ui is not None else None
        if not callable(push_fn):
            return
        lvl_enum = getattr(ui, "NotificationLevel", None)
        level = None
        if lvl_enum is not None:
            level = getattr(
                lvl_enum,
                level_name,
                getattr(lvl_enum, "RegularNotificationLevel", None),
            )
        try:
            if level is not None:
                try:
                    push_fn(level, text)
                    return
                except TypeError:
                    push_fn(text)
                    return
            push_fn(text)
        except Exception:
            pass

    def handle_message(
        self,
        raw_data: Any,
        send_fn: Callable[[dict[str, Any]], None],
        default_mode: str = "page",
    ) -> None:
        """Process incoming WebView2 bridge payload and send responses via `send_fn`."""
        try:
            msg = json.loads(raw_data) if isinstance(raw_data, str) else raw_data
        except Exception as exc:
            send_fn(
                {
                    "type": "action_result",
                    "ok": False,
                    "action": "parse_error",
                    "message": f"Invalid JSON message: {exc}",
                    "paths": [],
                }
            )
            return

        if not isinstance(msg, dict):
            return

        msg_type = str(msg.get("type") or "").strip()

        try:
            if msg_type == "set_language":
                language = normalize_language(msg.get("lang"))
                origin_mode = "dock" if str(msg.get("mode") or default_mode) == "dock" else "page"
                request_id = int(msg.get("request_id") or 0)
                with self._lock:
                    if request_id > 0 and request_id < self._last_language_requests.get(origin_mode, 0):
                        return
                    if request_id > 0:
                        self._last_language_requests[origin_mode] = request_id
                    self._language_revision += 1
                    revision = self._language_revision
                    self._manual_language = language
                    self._language_loaded = True
                    target = _resolve_storage_dir() / "ui_preferences.json"
                    target.parent.mkdir(parents=True, exist_ok=True)
                    temporary = target.with_suffix(".tmp")
                    temporary.write_text(json.dumps({"language": language}), encoding="utf8")
                    temporary.replace(target)
                    callbacks = list(self._listeners.values())
                if send_fn not in callbacks:
                    callbacks.append(send_fn)
                for callback in callbacks:
                    try:
                        callback({"type":"preferences_updated", "lang":language, "language_revision":revision, "request_id":request_id, "source_mode":origin_mode})
                    except Exception:
                        pass
                return

            if msg_type == "ready":
                mode = str(msg.get("mode") or default_mode)
                with self._lock:
                    view_mode = "dock" if mode == "dock" else "page"
                    self._listeners[view_mode] = send_fn
                    self._last_language_requests.pop(view_mode, None)
                init_ctx = self.build_initial_context(mode=mode)
                host_ctx = self.read_host_context()
                params = init_ctx["params"]
                vase_mesh = generate_vase_mesh(params, layer_height_mm=host_ctx["layer_height_mm"])
                report = analyze_printability(vase_mesh, params, host_context=host_ctx)

                send_fn({"type": "init_state", **init_ctx})
                send_fn({"type": "analysis_result", "report": report})
                return

            if msg_type == "sync_printer":
                host_ctx = self.read_host_context()
                printer_info = self.build_printer_payload(host_ctx)
                send_fn(
                    {
                        "type": "printer_updated",
                        "printer": printer_info,
                        "lang": host_ctx["lang"],
                        "theme": host_ctx["theme"],
                        "theme_explicit": bool(host_ctx.get("theme_explicit", False)),
                    }
                )
                raw_params = msg.get("params")
                if isinstance(raw_params, dict):
                    params = self.set_current_params(raw_params)
                    vase_mesh = generate_vase_mesh(params, layer_height_mm=host_ctx["layer_height_mm"])
                    report = analyze_printability(vase_mesh, params, host_context=host_ctx)
                    send_fn({"type": "analysis_result", "report": report})
                return

            if msg_type == "analyze":
                params = self.set_current_params(msg.get("params") or self.current_params)
                host_ctx = self.read_host_context()
                vase_mesh = generate_vase_mesh(params, layer_height_mm=host_ctx["layer_height_mm"])
                report = analyze_printability(vase_mesh, params, host_context=host_ctx)
                send_fn({"type": "analysis_result", "report": report})
                return

            if msg_type == "randomize":
                raw_seed = msg.get("seed")
                seed_val: int | None = None
                if raw_seed is not None and raw_seed != "":
                    try:
                        seed_val = int(raw_seed)
                    except (TypeError, ValueError):
                        seed_val = None
                base_params = normalize_params(msg.get("params") or self.current_params)
                randomized = generate_random_printable_params(seed=seed_val, current_params=base_params)
                params = self.set_current_params(randomized)
                send_fn(
                    {
                        "type": "params_updated",
                        "params": params,
                        "source": "randomize",
                    }
                )
                return

            if msg_type == "preset_save":
                params = self.set_current_params(msg.get("params") or self.current_params)
                preset_name = str(msg.get("name") or params.get("name") or "Meu Vaso").strip() or "Meu Vaso"
                preset_id = msg.get("id") or msg.get("preset_id")
                preset_id_str = str(preset_id).strip() if preset_id else None
                user_presets = save_user_preset(
                    self.get_presets_dir(),
                    name=preset_name,
                    params=params,
                    preset_id=preset_id_str,
                )
                send_fn(
                    {
                        "type": "presets_updated",
                        "user_presets": user_presets,
                    }
                )
                return

            if msg_type == "preset_delete":
                preset_id = str(msg.get("id") or msg.get("preset_id") or "").strip()
                user_presets = delete_user_preset(self.get_presets_dir(), preset_id=preset_id)
                send_fn(
                    {
                        "type": "presets_updated",
                        "user_presets": user_presets,
                    }
                )
                return

            if msg_type == "export_file":
                params = self.set_current_params(msg.get("params") or self.current_params)
                fmt = str(msg.get("format") or "3mf").strip().lower().lstrip(".")
                if fmt not in ("3mf", "stl"):
                    fmt = "3mf"
                include_saucer = bool(msg.get("include_saucer", False))

                host_ctx = self.read_host_context()
                lang = host_ctx["lang"]
                export_dir = self.get_export_dir()

                effective_params = self._prepare_effective_vase_params(
                    params,
                    is_stl_export=(fmt == "stl"),
                    include_saucer=include_saucer,
                )
                vase_mesh = generate_vase_mesh(
                    effective_params,
                    layer_height_mm=host_ctx["layer_height_mm"],
                )
                report = analyze_printability(vase_mesh, effective_params, host_context=host_ctx)

                raw_filename = str(msg.get("filename") or "").strip()
                if raw_filename:
                    base_stem = _slugify_filename(Path(raw_filename).stem, fallback="vaso")
                else:
                    base_stem = _slugify_filename(params.get("name", "vaso"), fallback="vaso")

                paths: list[str] = []
                if fmt == "3mf":
                    target_3mf = export_dir / f"{base_stem}.3mf"
                    host_cfg = self.read_full_host_config_snapshot(host_ctx)
                    cx = host_ctx["bed_x"] / 2.0
                    cy = host_ctx["bed_y"] / 2.0

                    vase_label = str(params.get("name") or translate_text("Vase", lang))

                    if include_saucer:
                        saucer_mesh = generate_saucer_mesh(effective_params)
                        vase_rx = float(vase_mesh.bounds_mm["size"][0]) / 2.0
                        saucer_rx = float(saucer_mesh.bounds_mm["size"][0]) / 2.0
                        gap_mm = 10.0
                        total_w = 2.0 * vase_rx + gap_mm + 2.0 * saucer_rx
                        vase_pos = (round(cx - total_w / 2.0 + vase_rx, 2), round(cy, 2), 0.0)
                        saucer_pos = (round(cx + total_w / 2.0 - saucer_rx, 2), round(cy, 2), 0.0)
                        saucer_label = translate_text("Saucer", lang)
                        items = [
                            (vase_label, vase_mesh, vase_pos),
                            (saucer_label, saucer_mesh, saucer_pos),
                        ]
                    else:
                        items = [(vase_label, vase_mesh, (round(cx, 2), round(cy, 2), 0.0))]

                    written_3mf = Path(
                        write_orca_3mf(target_3mf, items, effective_params, host_config=host_cfg)
                    )
                    paths.append(str(written_3mf))
                else:
                    vase_stl = self._write_stl_resilient(
                        export_dir,
                        base_stem,
                        vase_mesh,
                        header=f"OrcaVaseStudio:{base_stem}",
                    )
                    paths.append(str(vase_stl))
                    if include_saucer:
                        saucer_mesh = generate_saucer_mesh(effective_params)
                        saucer_suffix = "prato" if lang == "pt" else "saucer"
                        saucer_stl = self._write_stl_resilient(
                            export_dir,
                            f"{base_stem}_{saucer_suffix}",
                            saucer_mesh,
                            header=f"OrcaVaseStudio:{base_stem}_{saucer_suffix}",
                        )
                        paths.append(str(saucer_stl))

                open_mouth_note = ""
                if (
                    fmt == "stl"
                    and params.get("print_mode") == "spiral_vase"
                    and effective_params.get("print_mode") == "shelled_hollow"
                ):
                    open_mouth_note = translate_text(" (open-mouthed {mm} mm shell)", lang).replace("{mm}", f"{effective_params['wall_thickness_mm']:.1f}")

                ok_msg = translate_text("Exported successfully: {name}", lang).replace("{name}", Path(paths[0]).name) + open_mouth_note
                send_fn(
                    {
                        "type": "action_result",
                        "ok": True,
                        "action": "export_file",
                        "format": fmt,
                        "path": paths[0],
                        "paths": paths,
                        "message": ok_msg,
                        "report": report,
                    }
                )
                return

            if msg_type == "send_to_plater":
                params = self.set_current_params(msg.get("params") or self.current_params)
                include_saucer = bool(msg.get("include_saucer", False))
                auto_cfg = bool(params.get("auto_configure_slicer", True))

                host_ctx = self.read_host_context()
                lang = host_ctx["lang"]
                export_dir = self.get_export_dir()

                effective_params = self._prepare_effective_vase_params(
                    params,
                    is_stl_export=False,
                    include_saucer=include_saucer,
                )
                vase_mesh = generate_vase_mesh(
                    effective_params,
                    layer_height_mm=host_ctx["layer_height_mm"],
                )
                report = analyze_printability(vase_mesh, effective_params, host_context=host_ctx)

                base_stem = _slugify_filename(params.get("name", "vaso"), fallback="vaso")
                vase_stl = self._write_stl_resilient(
                    export_dir,
                    f"{base_stem}_plater",
                    vase_mesh,
                    header=f"OrcaVaseStudio:{base_stem}",
                )
                stl_paths = [str(vase_stl)]

                if include_saucer:
                    saucer_mesh = generate_saucer_mesh(effective_params)
                    saucer_suffix = "prato" if lang == "pt" else "saucer"
                    saucer_stl = self._write_stl_resilient(
                        export_dir,
                        f"{base_stem}_{saucer_suffix}_plater",
                        saucer_mesh,
                        header=f"OrcaVaseStudio:{base_stem}_{saucer_suffix}",
                    )
                    stl_paths.append(str(saucer_stl))

                copydata_payload = _format_other_instance_payload(stl_paths)
                updates: dict[str, str] = {}
                if auto_cfg:
                    updates = self._compute_process_preset_updates(
                        params=effective_params,
                        host_ctx=host_ctx,
                        include_saucer=include_saucer,
                    )

                native_host = _is_native_orca_host()
                copydata_delay = 0.06 if native_host else 0.01
                preset_delay = 0.45 if native_host else 0.01
                dispatch_outcome: dict[str, Any] = {
                    "ipc_ok": False,
                    "ipc_message": "",
                    "hwnd": None,
                    "thread_id": None,
                    "preset_applied": False,
                    "preset_error": None,
                }
                self._last_plater_outcome = dispatch_outcome

                def _plater_bg_worker() -> None:
                    dispatch_outcome["thread_id"] = threading.get_ident()
                    if copydata_delay > 0.0:
                        time.sleep(copydata_delay)

                    hwnd = _find_orca_mainframe_hwnd()
                    dispatch_outcome["hwnd"] = hwnd
                    ipc_ok, ipc_msg = _dispatch_copydata_to_hwnd(hwnd or 0, copydata_payload)
                    if not ipc_ok and sys.platform != "win32":
                        ipc_ok, ipc_msg = _dispatch_non_win32_plater_open(stl_paths)
                    dispatch_outcome["ipc_ok"] = ipc_ok
                    dispatch_outcome["ipc_message"] = ipc_msg

                    if auto_cfg and updates:
                        if preset_delay > 0.0:
                            time.sleep(preset_delay)
                        preset_res = self._apply_process_presets(updates)
                        dispatch_outcome["preset_applied"] = bool(preset_res.get("applied", False))
                        dispatch_outcome["preset_error"] = preset_res.get("error")

                worker = threading.Thread(
                    target=_plater_bg_worker,
                    name="OrcaVaseStudio-PlaterDispatch",
                    daemon=True,
                )
                self._last_plater_worker = worker
                worker.start()

                if not native_host:
                    # Safe to join in standalone/test harness; NEVER join on native wxWidgets UI thread!
                    worker.join(timeout=4.0)
                    slicer_configured = bool(dispatch_outcome.get("preset_applied", False))
                else:
                    process_ed = getattr(
                        getattr(getattr(orca, "host", None), "preset", None),
                        "process",
                        None,
                    )
                    slicer_configured = bool(auto_cfg and hasattr(process_ed, "begin_update"))

                saucer_spiral_note = ""
                if include_saucer and params.get("print_mode") == "spiral_vase":
                    saucer_spiral_note = translate_text(" (Converted to open hollow shell to slice vase + saucer together.)", lang)

                msg_text = translate_text("Sent to OrcaSlicer Plater ({n} object(s)).", lang).replace("{n}", str(len(stl_paths))) + saucer_spiral_note
                self._notify_host_toast(msg_text)

                send_fn(
                    {
                        "type": "action_result",
                        "ok": True,
                        "action": "send_to_plater",
                        "path": stl_paths[0],
                        "paths": stl_paths,
                        "message": msg_text,
                        "report": report,
                        "slicer_configured": slicer_configured,
                    }
                )
                return

            if msg_type == "open_exports_folder":
                export_dir = self.get_export_dir()
                lang = self.read_host_context()["lang"]
                startfile_fn = getattr(os, "startfile", None)
                if callable(startfile_fn) and (_is_native_orca_host() or _is_mock_callable(startfile_fn)):
                    try:
                        startfile_fn(str(export_dir))
                    except Exception:
                        pass
                elif sys.platform != "win32" and _is_native_orca_host():
                    try:
                        import subprocess

                        opener = "open" if sys.platform == "darwin" else "xdg-open"
                        subprocess.Popen(
                            [opener, str(export_dir)],
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                        )
                    except Exception:
                        pass

                msg_text = translate_text("Exports folder: {path}", lang).replace("{path}", str(export_dir))
                send_fn(
                    {
                        "type": "action_result",
                        "ok": True,
                        "action": "open_exports_folder",
                        "path": str(export_dir),
                        "paths": [str(export_dir)],
                        "message": msg_text,
                    }
                )
                return

            send_fn(
                {
                    "type": "action_result",
                    "ok": False,
                    "action": msg_type or "unknown",
                    "message": f"Unsupported message type: {msg_type!r}",
                    "paths": [],
                }
            )
        except Exception as exc:
            send_fn(
                {
                    "type": "action_result",
                    "ok": False,
                    "action": msg_type or "error",
                    "message": str(exc),
                    "paths": [],
                }
            )


_SHARED_CONTROLLER = VaseStudioController()

_SYNC_LIFECYCLE_EVENT_NAMES: frozenset[str] = frozenset(
    {"PresetSelected", "PresetSaved", "NewProject", "ProjectOpened"}
)
_VALID_DOCK_SIDES: frozenset[str] = frozenset({"left", "right", "bottom", "float"})


def _is_sync_lifecycle_event(event: Any) -> bool:
    """Match `orca.LifecycleEvent` enum values or names for preset/project changes."""
    ev_cls = getattr(orca, "LifecycleEvent", None)
    if ev_cls is not None:
        for nm in _SYNC_LIFECYCLE_EVENT_NAMES:
            cand = getattr(ev_cls, nm, None)
            if cand is not None and event == cand:
                return True
    ev_name = str(getattr(event, "name", event) or "")
    return any(k in ev_name for k in _SYNC_LIFECYCLE_EVENT_NAMES)


def _read_capability_config(cap: Any) -> dict[str, Any]:
    """Read `PythonPluginBase.get_config()` JSON string merged over `get_default_config()`."""
    defaults: dict[str, Any] = {}
    def_fn = getattr(cap, "get_default_config", None)
    if callable(def_fn):
        try:
            got_def = def_fn()
            if isinstance(got_def, dict):
                defaults = dict(got_def)
        except Exception:
            defaults = {}

    get_fn = getattr(cap, "get_config", None)
    if not callable(get_fn):
        return defaults
    try:
        raw = get_fn()
        if isinstance(raw, str) and raw.strip():
            parsed = json.loads(raw)
            if isinstance(parsed, dict):
                merged = dict(defaults)
                merged.update(parsed)
                return merged
        elif isinstance(raw, dict):
            merged = dict(defaults)
            merged.update(raw)
            return merged
    except Exception:
        pass
    return defaults


def _apply_capability_config_to_controller(
    controller: VaseStudioController,
    cfg: dict[str, Any],
) -> None:
    """Apply user-saved capability configuration overrides onto controller parameters."""
    if not cfg:
        return
    updates: dict[str, Any] = {}
    mode_val = cfg.get("default_print_mode")
    if mode_val in ("shelled_hollow", "spiral_vase"):
        updates["print_mode"] = mode_val
    if isinstance(cfg.get("auto_configure_slicer"), bool):
        updates["auto_configure_slicer"] = cfg["auto_configure_slicer"]
    if isinstance(cfg.get("stl_always_open_hollow"), bool):
        updates["stl_always_open_hollow"] = cfg["stl_always_open_hollow"]
    if updates:
        cur = controller.current_params
        cur.update(updates)
        controller.set_current_params(cur)


# ---------------------------------------------------------------------------
# OrcaSlicer Plugin Capabilities (Top-Bar Page + Docked Side Panel)
# ---------------------------------------------------------------------------


class VaseStudioPageCapability(orca.pages.PagesPluginCapabilityBase):
    """Full-screen top-bar tab (`Vase Studio`) beside Prepare / Preview / Device."""

    def __init__(self, controller: VaseStudioController | None = None) -> None:
        super().__init__()
        self._controller = controller or _SHARED_CONTROLLER

    def get_name(self) -> str:
        return "Vase Studio"

    def get_default_config(self) -> dict[str, Any]:
        return {
            "default_print_mode": "shelled_hollow",
            "auto_configure_slicer": True,
            "stl_always_open_hollow": True,
        }

    def on_load(self) -> None:
        _apply_capability_config_to_controller(
            self._controller,
            _read_capability_config(self),
        )

    def on_unload(self) -> None:
        with self._controller._lock:
            self._controller._listeners.pop("page", None)

    def get_icon(self) -> str:
        storage_dir = _resolve_storage_dir(in_callback=True)
        existing_candidates: list[Path] = []
        try:
            existing_candidates.append(Path(__file__).resolve().parent / "icon.svg")
        except Exception:
            pass
        existing_candidates.extend(
            [
                storage_dir / "icon.svg",
                _default_installed_plugin_dir() / "icon.svg",
            ]
        )
        for cand in existing_candidates:
            try:
                if cand.is_file() and cand.stat().st_size > 0:
                    return str(cand)
            except Exception:
                continue

        # Auto-materialize embedded `icon.svg` when user side-loaded only `orca_vase_generator.py`
        write_targets: list[Path] = [
            storage_dir / "icon.svg",
            _default_plugin_data_dir() / "icon.svg",
        ]
        try:
            write_targets.append(Path(__file__).resolve().parent / "icon.svg")
        except Exception:
            pass
        write_targets.append(Path.home() / "Documents" / "OrcaVaseStudio" / "icon.svg")

        seen_dirs: set[str] = set()
        for target in write_targets:
            key = str(target)
            if key in seen_dirs:
                continue
            seen_dirs.add(key)
            try:
                target.parent.mkdir(parents=True, exist_ok=True)
                with open(target, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(ICON_SVG_CONTENT)
                if target.is_file() and target.stat().st_size > 0:
                    return str(target)
            except Exception:
                continue
        return ""

    def get_ui(self) -> str:
        initial_ctx = self._controller.build_initial_context(mode="page")
        return get_studio_html(mode="page", initial_context=initial_ctx)

    def post_message(self, data: Any) -> None:
        super_post = getattr(super(), "post_message", None)
        if callable(super_post):
            super_post(data)

    def on_message(self, data: Any) -> None:
        if _open_support_requested(data, self.post_message):
            return
        self._controller.handle_message(
            raw_data=data,
            send_fn=self.post_message,
            default_mode="page",
        )

    def on_lifecycle_event(self, event: Any, ctx: Any = None) -> None:
        """Push live `printer_updated` + `analysis_result` whenever OrcaSlicer switches presets or projects."""
        if not _is_sync_lifecycle_event(event):
            return
        try:
            host_ctx = self._controller.read_host_context()
            printer_info = self._controller.build_printer_payload(host_ctx)
            self.post_message(
                {
                    "type": "printer_updated",
                    "printer": printer_info,
                    "lang": host_ctx["lang"],
                    "theme": host_ctx["theme"],
                    "theme_explicit": bool(host_ctx.get("theme_explicit", False)),
                }
            )
            params = self._controller.current_params
            vase_mesh = generate_vase_mesh(params, layer_height_mm=host_ctx["layer_height_mm"])
            report = analyze_printability(vase_mesh, params, host_context=host_ctx)
            self.post_message({"type": "analysis_result", "report": report})
        except Exception:
            pass


class VaseStudioDockCapability(orca.script.ScriptPluginCapabilityBase):
    """Opens/shows a docked right-hand Vase Studio panel directly beside the 3D Plater."""

    _active_panel: Any = None
    _panel_lock = threading.RLock()

    def __init__(self, controller: VaseStudioController | None = None) -> None:
        super().__init__()
        self._controller = controller or _SHARED_CONTROLLER

    def get_name(self) -> str:
        return "Orca Vase Studio - Painel Lateral"

    def get_default_config(self) -> dict[str, Any]:
        return {
            "dock": "right",
            "width": 420,
            "height": 780,
            "auto_configure_slicer": True,
            "stl_always_open_hollow": True,
        }

    def on_load(self) -> None:
        _apply_capability_config_to_controller(
            self._controller,
            _read_capability_config(self),
        )

    def on_unload(self) -> None:
        with self._controller._lock:
            self._controller._listeners.pop("dock", None)
        with self._panel_lock:
            VaseStudioDockCapability._active_panel = None

    def get_ui(self) -> str:
        initial_ctx = self._controller.build_initial_context(mode="dock")
        return get_studio_html(mode="dock", initial_context=initial_ctx)

    def _post_to_panel(self, payload: dict[str, Any]) -> None:
        with self._panel_lock:
            panel = VaseStudioDockCapability._active_panel
        if panel is None:
            return
        try:
            is_open_fn = getattr(panel, "is_open", None)
            if callable(is_open_fn) and not is_open_fn():
                return
            post_fn = getattr(panel, "post", None)
            if callable(post_fn):
                post_fn(payload)
        except Exception:
            pass

    def _on_panel_message(self, data: Any) -> None:
        if _open_support_requested(data, self._post_to_panel):
            return
        self._controller.handle_message(
            raw_data=data,
            send_fn=self._post_to_panel,
            default_mode="dock",
        )

    def _on_panel_close(self) -> None:
        with self._controller._lock:
            self._controller._listeners.pop("dock", None)
        with self._panel_lock:
            VaseStudioDockCapability._active_panel = None

    def on_message(self, data: Any) -> None:
        """Direct message entry point for testing or programmatic invocation."""
        self._on_panel_message(data)

    def on_lifecycle_event(self, event: Any, ctx: Any = None) -> None:
        """Keep any open docked side panel synced when OrcaSlicer switches presets or projects."""
        if not _is_sync_lifecycle_event(event):
            return
        with self._panel_lock:
            panel = VaseStudioDockCapability._active_panel
        if panel is None:
            return
        try:
            host_ctx = self._controller.read_host_context()
            printer_info = self._controller.build_printer_payload(host_ctx)
            self._post_to_panel(
                {
                    "type": "printer_updated",
                    "printer": printer_info,
                    "lang": host_ctx["lang"],
                    "theme": host_ctx["theme"],
                    "theme_explicit": bool(host_ctx.get("theme_explicit", False)),
                }
            )
            params = self._controller.current_params
            vase_mesh = generate_vase_mesh(params, layer_height_mm=host_ctx["layer_height_mm"])
            report = analyze_printability(vase_mesh, params, host_context=host_ctx)
            self._post_to_panel({"type": "analysis_result", "report": report})
        except Exception:
            pass

    def execute(self) -> Any:
        """Open or focus the docked Vase Studio panel beside the 3D Plater.

        Safe whether invoked on the main/UI thread (documented Wiki contract) or on
        `ScriptAsyncRuntime`'s background worker (`OrcaSlicer.dll` v2.5.1), as
        `orca.host.ui.create_dock_panel` marshals panel creation onto the UI thread.
        """
        cfg = _read_capability_config(self)
        _apply_capability_config_to_controller(self._controller, cfg)
        dock_side = str(cfg.get("dock") or "right").strip().lower()
        if dock_side not in _VALID_DOCK_SIDES:
            dock_side = "right"
        dock_w = max(280, min(960, int(_extract_first_float(cfg.get("width"), 420.0))))
        dock_h = max(360, min(1600, int(_extract_first_float(cfg.get("height"), 780.0))))

        with self._panel_lock:
            existing = VaseStudioDockCapability._active_panel

        if existing is not None:
            try:
                is_open_fn = getattr(existing, "is_open", None)
                if not callable(is_open_fn) or is_open_fn():
                    show_fn = getattr(existing, "show", None)
                    if callable(show_fn):
                        show_fn()
                    init_ctx = self._controller.build_initial_context(mode="dock")
                    self._post_to_panel({"type": "init_state", **init_ctx})
                    return _make_execution_result_success("Painel lateral Orca Vase Studio exibido.")
            except Exception:
                with self._panel_lock:
                    VaseStudioDockCapability._active_panel = None

        html = self.get_ui()
        host = getattr(orca, "host", None)
        ui = getattr(host, "ui", None) if host is not None else None
        create_dock_fn = getattr(ui, "create_dock_panel", None) if ui is not None else None

        if callable(create_dock_fn):
            panel = create_dock_fn(
                html,
                title="Orca Vase Studio",
                width=dock_w,
                height=dock_h,
                on_message=self._on_panel_message,
                on_close=self._on_panel_close,
                dock=dock_side,
            )
            with self._panel_lock:
                VaseStudioDockCapability._active_panel = panel
            if panel is not None:
                show_fn = getattr(panel, "show", None)
                if callable(show_fn):
                    try:
                        show_fn()
                    except Exception:
                        pass
            return _make_execution_result_success("Painel lateral Orca Vase Studio aberto.")

        # Fallback if `create_dock_panel` is unavailable in an older/mocked environment
        create_win_fn = getattr(ui, "create_window", None) if ui is not None else None
        if callable(create_win_fn):
            panel = create_win_fn(
                html,
                title="Orca Vase Studio",
                width=max(440, dock_w),
                height=max(800, dock_h),
                on_message=self._on_panel_message,
                on_close=self._on_panel_close,
            )
            with self._panel_lock:
                VaseStudioDockCapability._active_panel = panel
            return _make_execution_result_success("Janela Orca Vase Studio aberta.")

        return _make_execution_result_success("Orca Vase Studio pronto.")


# ---------------------------------------------------------------------------
# Single `@orca.plugin` Entry Point Class
# ---------------------------------------------------------------------------


@orca.plugin
class OrcaVaseStudioPlugin(orca.base):
    """OrcaSlicer 2.5.1+ Native Plugin Entry Point for Orca Vase Studio."""

    def __init__(self) -> None:
        super().__init__()

    def register_capabilities(self) -> None:
        plugin_dir = _default_installed_plugin_dir()
        plugin_data_dir = _default_plugin_data_dir()
        docs_dir = Path.home() / "Documents" / "OrcaVaseStudio"

        candidate_dirs: list[Path] = [
            plugin_dir,
            plugin_data_dir,
            docs_dir,
        ]
        for extra_fn in (
            lambda: Path(__file__).resolve().parent,
            lambda: _resolve_storage_dir(in_callback=False),
        ):
            try:
                extra_dir = extra_fn()
                if str(extra_dir).strip():
                    candidate_dirs.append(extra_dir)
            except Exception:
                continue

        fs_targets: list[str] = []
        for d in candidate_dirs:
            d_str = str(d).strip()
            if not d_str:
                continue
            cand = f"{d_str}/*"
            if cand not in fs_targets:
                fs_targets.append(cand)

        req_fn = getattr(orca, "request_permissions", None)
        if callable(req_fn):
            req_fn(
                fs_read=list(fs_targets),
                fs_readwrite=list(fs_targets),
                threading=True,
            )

        orca.register_capability(VaseStudioPageCapability)
        orca.register_capability(VaseStudioDockCapability)
