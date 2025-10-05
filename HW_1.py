# ========================================
# Розшифрування шифру Віженера без ключа
# Метод Касіскі + тест Фрідмана
# Автор: Чунту Артем (goit-pnc-hw-02)
# ========================================

import re
from collections import Counter
from itertools import combinations

ciphertext = """Vyc pkhojt xz rjv agxozfr dm zgrsibtac twplij. Rd ksbvaa hpv rls vctteps rjv ygmwyk ih hpv'j yxf. Hnv cgprkt gh as cyo rhl viyclzgke xurq rldmvki mpulgi mg t bkn mpactzya awy zmeycujgdg cl sepbrkwsa mvoegh. Afg ygvasyk, ah afg cmlxgz, wogt mh tpxmwizsb pq c dmsx cl ruivzkfegtdnp. Twvqg nfd ywtu uvsw ovycbbmj ic icclrxyir khxueu rpt vcxiuea ukkfdnh hvicn ajrpbbbm. Khxz gu r dpnzz. Khdzc yym ubbj sepbrkwsa fsgeicnq ke zttizzfjs rjzlvl oxv twl awcrxoozvd. Uvp vychx hnvrt pq jfnt. Mvkp agl rjv caxqz ko lomo scpnhowua afkeeh fsge ocsw Dvyjmm. Zyegl gu em hnqn khxue cj y bhfgc og hl kdkdkor sodr. Zqfih tfk neas utzrixb, ui bpkja npxmhke. Twhr kj yae. Hnv nxucvvccmv-ivnibpa ughewqv ou ycccghf wy kht yyiv mu Vorzbpu qgvgcz voj olu dctc xg o mcahz. Rjv lxgszvecaf-evlinfe uihsgmv mu Kcsrnipakjk xl hnv rpnc qw Apewhrn cvr uvcxgu nzs ddl hrat bb g xlpzq. Vyc bhfgc lxmc qw kpg tuimh wytk mu mvk juqqcek kpmhki ou afg rpibgz, sui afg dmgtzoky dm ytk adggojth pl vyc exflvci bqg fd pg wsgegmcek ktwwad. Nd hpvzqi wsyzrtz rq gpdos geyiogpx. Ckxb zyicnq vyyi tfk krjl ace zt ifumes. Um cirxlh nrs tafktya lmsgaioggj. Yc xhnzcps qadnpmve zn pu ytkghm wy rn juncibdgohce bhlpvpxla uw sifjg. Em pkhojt xz cxvp bhfhzd. Ioc cirxlh irn tentvqh xjkiyiogpx. Rwhimyt pub nrlvnomv agl rq kft tfzzsi plukpjfstks dm yp rpi. Owiv ack tkirjx oxv td afg rpibgz dailpkrjh ycx rn pyr. Himb mvk goxur qw txxk uw fdyk, vyc irdk ff psj vyc pkhy zs ioc cir dy hnv mjzgezyc. Yfud twl nqzli ht bzel vd hvcabbm, kht havfp'h vfgwt xz rjv rnis. Gcl pyr kj yi hbiv sjydctc pgr ypmqvj. Vymhx knf gd icpvyia hnv sjydctc sh gu rt iocki ntkwr. Khdzc yym gxoj kht zwosma wc yf ai afgzp exfoc. Ii pq vyc hisikaivp, ceb chh rzft, afck ygm fkrlaf kkipdkg. Jzvtyqkkw dy cvznxvl csmjm o cfrz vd cir haccj twhr vyc lhfq zs clu, efkeesd, miihj. Yycc vfokirz bkjyvksk kht hpvzqi bg oe arjmtu uxmv nzmhljh. Nc rtb lfrvptg r kpg tui mprgpx y jlslll iogpx yh ectx ah oc ffch gcz rdbppg zr. Ias ueln lvelqt ycx dazpli r shxzkjs iogpx gh mvgk ocl yfdggxg ok icacpjcar. Orc aga gu hsxms ajealqu."""

# ==========================================================
# 1️⃣ Тест Фрідмана: оцінка ймовірної довжини ключа
# ==========================================================
def friedman_test(text):
    text = ''.join([c.upper() for c in text if c.isalpha()])
    n = len(text)
    freqs = Counter(text)
    ic = sum(f * (f - 1) for f in freqs.values()) / (n * (n - 1))
    k_est = (0.027 * n) / ((0.065 - ic) + n * (ic - 0.038))
    return ic, round(k_est)

ic, key_length = friedman_test(ciphertext)
print(f"🔎 Індекс збігу: {ic:.4f}")
print(f"🔑 Ймовірна довжина ключа (Фрідман): {key_length}")

# ==========================================================
# 2️⃣ Метод Касіскі: пошук повторів і кратних відстаней
# ==========================================================
def kasiski_examination(text, seq_len=3):
    text = ''.join([c.upper() for c in text if c.isalpha()])
    repeats = {}
    for i in range(len(text) - seq_len):
        seq = text[i:i+seq_len]
        for j in range(i + seq_len, len(text) - seq_len):
            if text[j:j+seq_len] == seq:
                distance = j - i
                repeats.setdefault(seq, []).append(distance)
    distances = [d for dist in repeats.values() for d in dist]
    factors = []
    for d in distances:
        for i in range(2, min(20, d+1)):
            if d % i == 0:
                factors.append(i)
    counter = Counter(factors)
    return counter.most_common(5)

print("\n📏 Можливі довжини ключа (Касіскі):")
for length, count in kasiski_examination(ciphertext):
    print(f" - {length} (зустрічається {count} разів)")

# ==========================================================
# 3️⃣ Частотний аналіз (пробуємо знайти сам ключ)
# ==========================================================
def vigenere_decrypt(cipher, key):
    result = []
    key = key.upper()
    k = 0
    for c in cipher:
        if c.isalpha():
            shift = ord(key[k % len(key)]) - 65
            base = 65 if c.isupper() else 97
            result.append(chr((ord(c.upper()) - 65 - shift) % 26 + 65))
            k += 1
        else:
            result.append(c)
    return ''.join(result)

# Ти можеш вручну спробувати кілька довжин ключа і підставити:
possible_keys = ["CRYPTOGRAPHY", "SECRET", "MATRIX"]
for key in possible_keys:
    print(f"\n🔐 Спроба ключа: {key}")
    print(vigenere_decrypt(ciphertext, key)[:300], "...")
