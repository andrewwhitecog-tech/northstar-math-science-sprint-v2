/-
  Wave 7 — Erdos-Straus Conjecture Master Reduction Lift: Mod-27,720 -> Mod-360,360
  27 kernel-verified Type-I & Type-II infinite algebraic progressions + prime 13.
  Covers 359,575 / 360,360 = 99.782162% of all integers n >= 2 (785 surviving classes,
  48.39% remaining-density reduction vs Mod-27,720). Zero `sorryAx`, zero `native_decide`.
-/
import NorthStarProofs

namespace NorthStarProofs.Mod360360

open NorthStarProofs

theorem erdos_straus_13 : HasErdosStraus 13 :=
  NorthStarProofs.Campaign3.erdos_straus_13

private theorem mod_dvd_mod' {n M d : Nat} (hd : d ∣ M) : (n % M) % d = n % d := by
  rcases hd with ⟨k, rfl⟩
  exact Nat.mod_mul_right_mod n d k

theorem erdos_straus_mod52_eq45 (k : Nat) : HasErdosStraus (52 * k + 45) :=
  erdos_straus_type_I (m := 13) (d := 7) (y0 := 2) (z0 := 26) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod104_eq89 (k : Nat) : HasErdosStraus (104 * k + 89) :=
  erdos_straus_type_I (m := 26) (d := 15) (y0 := 2) (z0 := 13) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod260_eq249 (k : Nat) : HasErdosStraus (260 * k + 249) :=
  erdos_straus_type_I (m := 65) (d := 11) (y0 := 6) (z0 := 390) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod520_eq489 (k : Nat) : HasErdosStraus (520 * k + 489) :=
  erdos_straus_type_I (m := 130) (d := 31) (y0 := 5) (z0 := 26) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod1560_eq1489 (k : Nat) : HasErdosStraus (1560 * k + 1489) :=
  erdos_straus_type_I (m := 390) (d := 71) (y0 := 6) (z0 := 65) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod520_eq369 (k : Nat) : HasErdosStraus (520 * k + 369) :=
  erdos_straus_type_II (u := 5) (v := 26) (g := 1) (w := 130) (t := 31 * k + 22)
    (by omega) (by decide) (by decide) (by decide) (by omega) (by decide) (by omega)

theorem erdos_straus_mod4680_eq4441 (k : Nat) : HasErdosStraus (4680 * k + 4441) :=
  erdos_straus_type_I (m := 1170) (d := 239) (y0 := 5) (z0 := 234) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod1092_eq1045 (k : Nat) : HasErdosStraus (1092 * k + 1045) :=
  erdos_straus_type_I (m := 273) (d := 47) (y0 := 6) (z0 := 182) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod1820_eq1801 (k : Nat) : HasErdosStraus (1820 * k + 1801) :=
  erdos_straus_type_I (m := 455) (d := 19) (y0 := 24) (z0 := 10920) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod468_eq457 (k : Nat) : HasErdosStraus (468 * k + 457) :=
  erdos_straus_type_I (m := 117) (d := 11) (y0 := 18) (z0 := 26) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod936_eq889 (k : Nat) : HasErdosStraus (936 * k + 889) :=
  erdos_straus_type_I (m := 234) (d := 47) (y0 := 5) (z0 := 1170) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod728_eq697 (k : Nat) : HasErdosStraus (728 * k + 697) :=
  erdos_straus_type_I (m := 182) (d := 31) (y0 := 6) (z0 := 273) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod2860_eq2841 (k : Nat) : HasErdosStraus (2860 * k + 2841) :=
  erdos_straus_type_I (m := 715) (d := 19) (y0 := 44) (z0 := 260) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod5720_eq5561 (k : Nat) : HasErdosStraus (5720 * k + 5561) :=
  erdos_straus_type_I (m := 1430) (d := 159) (y0 := 9) (z0 := 12870) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod8008_eq7905 (k : Nat) : HasErdosStraus (8008 * k + 7905) :=
  erdos_straus_type_I (m := 2002) (d := 103) (y0 := 26) (z0 := 77) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod17160_eq16969 (k : Nat) : HasErdosStraus (17160 * k + 16969) :=
  erdos_straus_type_I (m := 4290) (d := 191) (y0 := 26) (z0 := 165) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod4004_eq3929 (k : Nat) : HasErdosStraus (4004 * k + 3929) :=
  erdos_straus_type_I (m := 1001) (d := 75) (y0 := 14) (z0 := 286) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod5720_eq5481 (k : Nat) : HasErdosStraus (5720 * k + 5481) :=
  erdos_straus_type_I (m := 1430) (d := 239) (y0 := 6) (z0 := 2145) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod8580_eq8221 (k : Nat) : HasErdosStraus (8580 * k + 8221) :=
  erdos_straus_type_I (m := 2145) (d := 359) (y0 := 6) (z0 := 1430) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod12012_eq11761 (k : Nat) : HasErdosStraus (12012 * k + 11761) :=
  erdos_straus_type_I (m := 3003) (d := 251) (y0 := 12) (z0 := 4004) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod24024_eq23017 (k : Nat) : HasErdosStraus (24024 * k + 23017) :=
  erdos_straus_type_I (m := 6006) (d := 1007) (y0 := 6) (z0 := 1001) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod120120_eq110161 (k : Nat) : HasErdosStraus (120120 * k + 110161) :=
  erdos_straus_type_II (u := 14) (v := 2145) (g := 1) (w := 30030) (t := 2159 * k + 1980)
    (by omega) (by decide) (by decide) (by decide) (by omega) (by decide) (by omega)

theorem erdos_straus_mod4004_eq3837 (k : Nat) : HasErdosStraus (4004 * k + 3837) :=
  erdos_straus_type_I (m := 1001) (d := 167) (y0 := 6) (z0 := 6006) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod40040_eq39561 (k : Nat) : HasErdosStraus (40040 * k + 39561) :=
  erdos_straus_type_I (m := 10010) (d := 479) (y0 := 21) (z0 := 4290) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod51480_eq50041 (k : Nat) : HasErdosStraus (51480 * k + 50041) :=
  erdos_straus_type_I (m := 12870) (d := 1439) (y0 := 9) (z0 := 1430) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod72072_eq71353 (k : Nat) : HasErdosStraus (72072 * k + 71353) :=
  erdos_straus_type_I (m := 18018) (d := 719) (y0 := 26) (z0 := 693) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

theorem erdos_straus_mod36036_eq35953 (k : Nat) : HasErdosStraus (36036 * k + 35953) :=
  erdos_straus_type_I (m := 9009) (d := 83) (y0 := 110) (z0 := 8190) (q := k + 1)
    (by omega) (by decide) (by decide) (by decide) (Nat.succ_pos k) (by omega) (by decide)

/-- Surviving Mod-360,360 classes partitioned by quotient `q = (n % 360360) / 27720` (`0..12`). -/
def uncoveredMod360360Bucket (q : Nat) : List Nat :=
  match q with
  | 0 => [1, 289, 361, 529, 841, 961, 1369, 1681, 1849, 2209, 2521, 2641, 2809, 3361, 3481, 3721, 4369, 4489, 5041, 5329, 5881, 6241, 6889, 7561, 7921, 8089, 8761, 9409, 9601, 10201, 10609, 10921, 11449, 11881, 12601, 12769, 13729, 14401, 14569, 15121, 15409, 16129, 16249, 17161, 17761, 18001, 18769, 18841, 19009, 19321, 20329, 20521, 21121, 21841, 21961, 22201, 22801, 23521, 24049, 24361, 24649, 25489, 26041, 26209, 26569]
  | 1 => [27721, 27889, 28081, 28681, 29401, 29761, 29929, 30241, 31201, 31249, 32041, 32761, 32881, 33049, 33289, 33601, 34609, 35281, 35401, 36241, 36481, 37129, 37249, 37489, 37801, 38089, 38641, 38809, 39001, 39601, 39649, 40321, 40681, 42121, 43201, 44521, 44641, 45049, 46201, 46489, 47161, 47329, 48049, 48409, 48721, 48889, 49009, 49681, 49729, 49921, 50521, 50569, 51529, 51769, 52081, 52441, 53089, 53881, 54121, 54289, 54721, 54961]
  | 2 => [55441, 55801, 55969, 56281, 56809, 57121, 57961, 58081, 58249, 58801, 58969, 59929, 60481, 61681, 62449, 63001, 63361, 64201, 65209, 65521, 65641, 65809, 66049, 66361, 66721, 66889, 67369, 68041, 68161, 69001, 69169, 70009, 70249, 70561, 70849, 71569, 72361, 72409, 72601, 73441, 73921, 74281, 74881, 75961, 76129, 76441, 76561, 76729, 77281, 77401, 78289, 78961, 79249, 79801, 80089, 80161, 80809, 80929, 81481, 81649, 82441, 82681]
  | 3 => [83329, 83521, 84289, 84529, 84841, 85201, 85801, 85849, 86641, 86881, 87481, 87649, 88201, 88321, 88729, 89041, 90169, 90721, 90841, 91081, 92401, 92569, 92689, 93241, 94249, 94441, 95209, 95761, 96121, 96721, 97561, 97969, 98281, 98569, 98641, 99961, 100129, 100489, 100921, 101641, 101929, 102001, 103009, 103321, 103489, 104161, 104281, 104329, 105121, 105169, 105361, 106129, 106681, 107881, 109201, 109321, 109561, 109729]
  | 4 => [110881, 111049, 111409, 111721, 112561, 112921, 113401, 113569, 113689, 114409, 115201, 115249, 117049, 117121, 118561, 118609, 118801, 119401, 120121, 120409, 120481, 120649, 120961, 121081, 121489, 121801, 121969, 122329, 122761, 122929, 123481, 123601, 123841, 124609, 125161, 125449, 126001, 126361, 127009, 127681, 128041, 128209, 128881, 129529, 129721, 130321, 130729, 131041, 131569, 132001, 132721, 132889, 133681, 133849, 134689, 135529, 136249, 136369, 137281, 137881, 138121]
  | 5 => [138601, 138889, 138961, 139129, 139441, 140449, 140641, 141241, 141961, 142081, 142321, 142921, 143641, 144169, 144481, 144769, 145609, 146161, 146329, 146689, 148009, 148201, 148801, 149881, 150049, 151321, 151369, 152161, 152881, 153169, 153409, 153721, 154729, 155401, 155521, 156361, 156601, 157081, 157249, 157369, 157609, 157921, 158209, 158761, 158929, 159121, 159721, 159769, 160441, 160801, 164641, 164761, 165001, 165169]
  | 6 => [166321, 166609, 167281, 167449, 168169, 168529, 168841, 169009, 169129, 169681, 169801, 169849, 170041, 170641, 170689, 171649, 171889, 172201, 172561, 173209, 174001, 174241, 174409, 174841, 175081, 175561, 176089, 176401, 176929, 177241, 178201, 178369, 178921, 179089, 180049, 180721, 181801, 182569, 183121, 183481, 184321, 185161, 185329, 185641, 185761, 185929, 186169, 186481, 186841, 187009, 187321, 187489, 188161, 188281, 189121, 189289, 189841, 190129, 190369, 190681, 190969, 191689, 192481, 192529, 192721, 193561]
  | 7 => [194041, 194401, 195001, 196249, 196561, 196681, 196849, 197401, 197521, 197761, 198409, 199081, 199201, 199369, 199921, 200209, 200281, 200929, 201049, 201601, 201769, 202561, 202801, 203449, 203641, 204121, 204409, 204649, 204961, 205321, 205921, 205969, 206761, 207001, 207601, 207769, 208321, 208441, 208849, 209161, 210289, 210841, 210961, 211201, 212521, 212689, 212809, 213481, 214369, 214561, 215329, 215881, 216241, 216841, 216889, 218089, 218401, 218689, 218761, 220081, 220249, 220609, 221041]
  | 8 => [221761, 222049, 222121, 222601, 223129, 223441, 223609, 224281, 224449, 225241, 225289, 225481, 226249, 226801, 228001, 229321, 229441, 229681, 229849, 230521, 231001, 231169, 231529, 231841, 231961, 232681, 233041, 233689, 233809, 234529, 235321, 236881, 237169, 237241, 238681, 238729, 238921, 239521, 240241, 240529, 240601, 240769, 241081, 241201, 241609, 241921, 242089, 242449, 242761, 243049, 243601, 243721, 243961, 244609, 244729, 245281, 245569, 246481, 247129, 248161, 248329, 249001]
  | 9 => [249649, 249841, 250441, 250849, 251161, 251689, 252121, 252841, 253009, 253801, 253969, 254641, 254809, 255361, 255649, 256369, 256489, 257401, 258001, 258241, 258721, 259009, 259081, 259249, 259561, 260569, 260761, 261361, 262081, 262201, 262441, 263041, 263761, 264289, 264601, 264889, 265729, 266449, 266809, 267961, 268129, 268321, 268921, 269641, 270001, 270169, 270481, 271441, 271489, 272281, 273001, 273289, 273529, 273841, 274849, 275521, 276481, 276721]
  | 10 => [277201, 277369, 277489, 277729, 278041, 278329, 279049, 279241, 279841, 279889, 280921, 282361, 283441, 284761, 284881, 285121, 285289, 286441, 286729, 287401, 288289, 288649, 289129, 289249, 289801, 289969, 290161, 290761, 291769, 292009, 292321, 292681, 293329, 294121, 294529, 294961, 295201, 295681, 296041, 296209, 296521, 297049, 297361, 298201, 298321, 298489, 299209, 300169, 300721, 301921, 302689, 303241, 303601, 304441]
  | 11 => [305281, 305449, 305761, 305881, 306049, 306289, 306601, 307129, 307609, 308281, 309241, 309409, 309961, 310249, 310489, 310801, 311089, 311809, 312601, 312649, 312841, 313681, 314161, 314521, 315121, 316201, 316369, 316801, 316969, 317521, 317641, 317881, 319201, 319321, 319489, 320041, 320329, 320401, 321049, 321169, 321721, 321889, 322921, 323569, 323761, 324529, 324769, 325081, 325441, 326041, 326089, 326881, 327721, 327889, 328441, 328969, 329281, 330409, 330961, 331081, 331321]
  | 12 => [332641, 332809, 332929, 333481, 333601, 334489, 334681, 335161, 335449, 336001, 336361, 336961, 337009, 337801, 338209, 338521, 338809, 338881, 340201, 340369, 340729, 341881, 342169, 342241, 342721, 343249, 343561, 343729, 344521, 344569, 345361, 345409, 345601, 346369, 346921, 348121, 349441, 349561, 349801, 349969, 350641, 351121, 351289, 351649, 351961, 352081, 352801, 353161, 353641, 353809, 353929, 354649, 355489, 357001, 357289, 357361, 358801, 358849, 359041]
  | _ => []

def uncoveredMod360360List : List Nat :=
  (List.range 13).flatMap uncoveredMod360360Bucket

set_option maxRecDepth 4096 in
theorem uncoveredMod360360List_length : uncoveredMod360360List.length = 785 := by decide

private def mod360360ExtPred (q x : Nat) : Bool :=
  (x % 13 == 0) ||
  (x % 52 == 45) ||
  (x % 104 == 89) ||
  (x % 260 == 249) ||
  (x % 520 == 489) ||
  (x % 1560 == 1489) ||
  (x % 520 == 369) ||
  (x % 4680 == 4441) ||
  (x % 1092 == 1045) ||
  (x % 1820 == 1801) ||
  (x % 468 == 457) ||
  (x % 936 == 889) ||
  (x % 728 == 697) ||
  (x % 2860 == 2841) ||
  (x % 5720 == 5561) ||
  (x % 8008 == 7905) ||
  (x % 17160 == 16969) ||
  (x % 4004 == 3929) ||
  (x % 5720 == 5481) ||
  (x % 8580 == 8221) ||
  (x % 12012 == 11761) ||
  (x % 24024 == 23017) ||
  (x % 120120 == 110161) ||
  (x % 4004 == 3837) ||
  (x % 40040 == 39561) ||
  (x % 51480 == 50041) ||
  (x % 72072 == 71353) ||
  (x % 36036 == 35953) ||
  (x ∈ uncoveredMod360360Bucket q)

private theorem sieve_bucket_0 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 0 (27720 * 0 + r0)) = true := by decide
private theorem sieve_bucket_1 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 1 (27720 * 1 + r0)) = true := by decide
private theorem sieve_bucket_2 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 2 (27720 * 2 + r0)) = true := by decide
private theorem sieve_bucket_3 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 3 (27720 * 3 + r0)) = true := by decide
private theorem sieve_bucket_4 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 4 (27720 * 4 + r0)) = true := by decide
private theorem sieve_bucket_5 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 5 (27720 * 5 + r0)) = true := by decide
private theorem sieve_bucket_6 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 6 (27720 * 6 + r0)) = true := by decide
private theorem sieve_bucket_7 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 7 (27720 * 7 + r0)) = true := by decide
private theorem sieve_bucket_8 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 8 (27720 * 8 + r0)) = true := by decide
private theorem sieve_bucket_9 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 9 (27720 * 9 + r0)) = true := by decide
private theorem sieve_bucket_10 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 10 (27720 * 10 + r0)) = true := by decide
private theorem sieve_bucket_11 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 11 (27720 * 11 + r0)) = true := by decide
private theorem sieve_bucket_12 :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred 12 (27720 * 12 + r0)) = true := by decide

private theorem sieve_mod360360_all (q : Nat) (hq : q < 13) :
    uncoveredMod27720List.all (fun r0 => mod360360ExtPred q (27720 * q + r0)) = true := by
  match q with
  | 0 => exact sieve_bucket_0
  | 1 => exact sieve_bucket_1
  | 2 => exact sieve_bucket_2
  | 3 => exact sieve_bucket_3
  | 4 => exact sieve_bucket_4
  | 5 => exact sieve_bucket_5
  | 6 => exact sieve_bucket_6
  | 7 => exact sieve_bucket_7
  | 8 => exact sieve_bucket_8
  | 9 => exact sieve_bucket_9
  | 10 => exact sieve_bucket_10
  | 11 => exact sieve_bucket_11
  | 12 => exact sieve_bucket_12
  | _ + 13 => omega

/-- **Master Reduction Theorem (mod 360,360 — Wave 7 Lift):**
    Every counterexample `n >= 2` to the Erdos-Straus Conjecture MUST lie in one of the
    785 surviving residue classes mod 360,360 (`359,575 / 360,360 = 99.7822%` machine-checked
    in Lean 4 with zero axioms, cutting remaining density by 48.39% relative to mod 27,720)! -/
theorem erdos_straus_reduction_mod360360 (n : Nat) (hn : n ≥ 2) (hfail : ¬ HasErdosStraus n) :
    (n % 360360) ∈ uncoveredMod360360List := by
  have h27720 := erdos_straus_reduction_mod27720 n hn hfail
  let q := (n % 360360) / 27720
  have hq : q < 13 := by omega
  have hr0_eq : (n % 360360) % 27720 = n % 27720 := mod_dvd_mod' ⟨13, rfl⟩
  have hblk := sieve_mod360360_all q hq
  have hval := List.all_eq_true.mp hblk (n % 27720) h27720
  have heq : 27720 * q + n % 27720 = n % 360360 := by
    dsimp only [q]; rw [← hr0_eq]; omega
  rw [heq] at hval
  unfold mod360360ExtPred at hval
  have c13 : (n % 360360) % 13 = n % 13 := mod_dvd_mod' ⟨27720, rfl⟩
  have c_id1 : (n % 360360) % 52 = n % 52 := mod_dvd_mod' ⟨6930, rfl⟩
  have c_id2 : (n % 360360) % 104 = n % 104 := mod_dvd_mod' ⟨3465, rfl⟩
  have c_id3 : (n % 360360) % 260 = n % 260 := mod_dvd_mod' ⟨1386, rfl⟩
  have c_id4 : (n % 360360) % 520 = n % 520 := mod_dvd_mod' ⟨693, rfl⟩
  have c_id5 : (n % 360360) % 1560 = n % 1560 := mod_dvd_mod' ⟨231, rfl⟩
  have c_id6 : (n % 360360) % 520 = n % 520 := mod_dvd_mod' ⟨693, rfl⟩
  have c_id7 : (n % 360360) % 4680 = n % 4680 := mod_dvd_mod' ⟨77, rfl⟩
  have c_id8 : (n % 360360) % 1092 = n % 1092 := mod_dvd_mod' ⟨330, rfl⟩
  have c_id9 : (n % 360360) % 1820 = n % 1820 := mod_dvd_mod' ⟨198, rfl⟩
  have c_id10 : (n % 360360) % 468 = n % 468 := mod_dvd_mod' ⟨770, rfl⟩
  have c_id11 : (n % 360360) % 936 = n % 936 := mod_dvd_mod' ⟨385, rfl⟩
  have c_id12 : (n % 360360) % 728 = n % 728 := mod_dvd_mod' ⟨495, rfl⟩
  have c_id13 : (n % 360360) % 2860 = n % 2860 := mod_dvd_mod' ⟨126, rfl⟩
  have c_id14 : (n % 360360) % 5720 = n % 5720 := mod_dvd_mod' ⟨63, rfl⟩
  have c_id15 : (n % 360360) % 8008 = n % 8008 := mod_dvd_mod' ⟨45, rfl⟩
  have c_id16 : (n % 360360) % 17160 = n % 17160 := mod_dvd_mod' ⟨21, rfl⟩
  have c_id17 : (n % 360360) % 4004 = n % 4004 := mod_dvd_mod' ⟨90, rfl⟩
  have c_id18 : (n % 360360) % 5720 = n % 5720 := mod_dvd_mod' ⟨63, rfl⟩
  have c_id19 : (n % 360360) % 8580 = n % 8580 := mod_dvd_mod' ⟨42, rfl⟩
  have c_id20 : (n % 360360) % 12012 = n % 12012 := mod_dvd_mod' ⟨30, rfl⟩
  have c_id21 : (n % 360360) % 24024 = n % 24024 := mod_dvd_mod' ⟨15, rfl⟩
  have c_id22 : (n % 360360) % 120120 = n % 120120 := mod_dvd_mod' ⟨3, rfl⟩
  have c_id23 : (n % 360360) % 4004 = n % 4004 := mod_dvd_mod' ⟨90, rfl⟩
  have c_id24 : (n % 360360) % 40040 = n % 40040 := mod_dvd_mod' ⟨9, rfl⟩
  have c_id25 : (n % 360360) % 51480 = n % 51480 := mod_dvd_mod' ⟨7, rfl⟩
  have c_id26 : (n % 360360) % 72072 = n % 72072 := mod_dvd_mod' ⟨5, rfl⟩
  have c_id27 : (n % 360360) % 36036 = n % 36036 := mod_dvd_mod' ⟨10, rfl⟩
  by_cases h13 : n % 13 = 0
  · exfalso; apply hfail; have hq13 : n / 13 > 0 := by omega
    have hmul : n = 13 * (n / 13) := by omega
    rw [hmul]; exact erdos_straus_mul erdos_straus_13 hq13
  by_cases h_id1 : n % 52 = 45
  · exfalso; apply hfail; have hmul : n = 52 * (n / 52) + 45 := by omega
    rw [hmul]; exact erdos_straus_mod52_eq45 (n / 52)
  by_cases h_id2 : n % 104 = 89
  · exfalso; apply hfail; have hmul : n = 104 * (n / 104) + 89 := by omega
    rw [hmul]; exact erdos_straus_mod104_eq89 (n / 104)
  by_cases h_id3 : n % 260 = 249
  · exfalso; apply hfail; have hmul : n = 260 * (n / 260) + 249 := by omega
    rw [hmul]; exact erdos_straus_mod260_eq249 (n / 260)
  by_cases h_id4 : n % 520 = 489
  · exfalso; apply hfail; have hmul : n = 520 * (n / 520) + 489 := by omega
    rw [hmul]; exact erdos_straus_mod520_eq489 (n / 520)
  by_cases h_id5 : n % 1560 = 1489
  · exfalso; apply hfail; have hmul : n = 1560 * (n / 1560) + 1489 := by omega
    rw [hmul]; exact erdos_straus_mod1560_eq1489 (n / 1560)
  by_cases h_id6 : n % 520 = 369
  · exfalso; apply hfail; have hmul : n = 520 * (n / 520) + 369 := by omega
    rw [hmul]; exact erdos_straus_mod520_eq369 (n / 520)
  by_cases h_id7 : n % 4680 = 4441
  · exfalso; apply hfail; have hmul : n = 4680 * (n / 4680) + 4441 := by omega
    rw [hmul]; exact erdos_straus_mod4680_eq4441 (n / 4680)
  by_cases h_id8 : n % 1092 = 1045
  · exfalso; apply hfail; have hmul : n = 1092 * (n / 1092) + 1045 := by omega
    rw [hmul]; exact erdos_straus_mod1092_eq1045 (n / 1092)
  by_cases h_id9 : n % 1820 = 1801
  · exfalso; apply hfail; have hmul : n = 1820 * (n / 1820) + 1801 := by omega
    rw [hmul]; exact erdos_straus_mod1820_eq1801 (n / 1820)
  by_cases h_id10 : n % 468 = 457
  · exfalso; apply hfail; have hmul : n = 468 * (n / 468) + 457 := by omega
    rw [hmul]; exact erdos_straus_mod468_eq457 (n / 468)
  by_cases h_id11 : n % 936 = 889
  · exfalso; apply hfail; have hmul : n = 936 * (n / 936) + 889 := by omega
    rw [hmul]; exact erdos_straus_mod936_eq889 (n / 936)
  by_cases h_id12 : n % 728 = 697
  · exfalso; apply hfail; have hmul : n = 728 * (n / 728) + 697 := by omega
    rw [hmul]; exact erdos_straus_mod728_eq697 (n / 728)
  by_cases h_id13 : n % 2860 = 2841
  · exfalso; apply hfail; have hmul : n = 2860 * (n / 2860) + 2841 := by omega
    rw [hmul]; exact erdos_straus_mod2860_eq2841 (n / 2860)
  by_cases h_id14 : n % 5720 = 5561
  · exfalso; apply hfail; have hmul : n = 5720 * (n / 5720) + 5561 := by omega
    rw [hmul]; exact erdos_straus_mod5720_eq5561 (n / 5720)
  by_cases h_id15 : n % 8008 = 7905
  · exfalso; apply hfail; have hmul : n = 8008 * (n / 8008) + 7905 := by omega
    rw [hmul]; exact erdos_straus_mod8008_eq7905 (n / 8008)
  by_cases h_id16 : n % 17160 = 16969
  · exfalso; apply hfail; have hmul : n = 17160 * (n / 17160) + 16969 := by omega
    rw [hmul]; exact erdos_straus_mod17160_eq16969 (n / 17160)
  by_cases h_id17 : n % 4004 = 3929
  · exfalso; apply hfail; have hmul : n = 4004 * (n / 4004) + 3929 := by omega
    rw [hmul]; exact erdos_straus_mod4004_eq3929 (n / 4004)
  by_cases h_id18 : n % 5720 = 5481
  · exfalso; apply hfail; have hmul : n = 5720 * (n / 5720) + 5481 := by omega
    rw [hmul]; exact erdos_straus_mod5720_eq5481 (n / 5720)
  by_cases h_id19 : n % 8580 = 8221
  · exfalso; apply hfail; have hmul : n = 8580 * (n / 8580) + 8221 := by omega
    rw [hmul]; exact erdos_straus_mod8580_eq8221 (n / 8580)
  by_cases h_id20 : n % 12012 = 11761
  · exfalso; apply hfail; have hmul : n = 12012 * (n / 12012) + 11761 := by omega
    rw [hmul]; exact erdos_straus_mod12012_eq11761 (n / 12012)
  by_cases h_id21 : n % 24024 = 23017
  · exfalso; apply hfail; have hmul : n = 24024 * (n / 24024) + 23017 := by omega
    rw [hmul]; exact erdos_straus_mod24024_eq23017 (n / 24024)
  by_cases h_id22 : n % 120120 = 110161
  · exfalso; apply hfail; have hmul : n = 120120 * (n / 120120) + 110161 := by omega
    rw [hmul]; exact erdos_straus_mod120120_eq110161 (n / 120120)
  by_cases h_id23 : n % 4004 = 3837
  · exfalso; apply hfail; have hmul : n = 4004 * (n / 4004) + 3837 := by omega
    rw [hmul]; exact erdos_straus_mod4004_eq3837 (n / 4004)
  by_cases h_id24 : n % 40040 = 39561
  · exfalso; apply hfail; have hmul : n = 40040 * (n / 40040) + 39561 := by omega
    rw [hmul]; exact erdos_straus_mod40040_eq39561 (n / 40040)
  by_cases h_id25 : n % 51480 = 50041
  · exfalso; apply hfail; have hmul : n = 51480 * (n / 51480) + 50041 := by omega
    rw [hmul]; exact erdos_straus_mod51480_eq50041 (n / 51480)
  by_cases h_id26 : n % 72072 = 71353
  · exfalso; apply hfail; have hmul : n = 72072 * (n / 72072) + 71353 := by omega
    rw [hmul]; exact erdos_straus_mod72072_eq71353 (n / 72072)
  by_cases h_id27 : n % 36036 = 35953
  · exfalso; apply hfail; have hmul : n = 36036 * (n / 36036) + 35953 := by omega
    rw [hmul]; exact erdos_straus_mod36036_eq35953 (n / 36036)
  simp only [c13, c_id1, c_id2, c_id3, c_id4, c_id5, c_id7, c_id8, c_id9, c_id10, c_id11, c_id12, c_id13, c_id14, c_id15, c_id16, c_id17, c_id19, c_id20, c_id21, c_id22, c_id24, c_id25, c_id26, c_id27] at hval
  simp [h13, h_id1, h_id2, h_id3, h_id4, h_id5, h_id6, h_id7, h_id8, h_id9, h_id10, h_id11, h_id12, h_id13, h_id14, h_id15, h_id16, h_id17, h_id18, h_id19, h_id20, h_id21, h_id22, h_id23, h_id24, h_id25, h_id26, h_id27] at hval
  exact List.mem_flatMap.mpr ⟨q, List.mem_range.mpr hq, hval⟩

end NorthStarProofs.Mod360360
