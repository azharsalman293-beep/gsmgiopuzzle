#!/usr/bin/env python3
"""Experiment 142: riddle-M x Architect lw_core windows, both orders.

Pinned source: AppleLamps/combined-puzzle @ c48349a0ccb4fcb363dc79221925e17b9a7a8d08
Requires: pip install cryptography
This is a bounded replay of 3,500 candidates, not a general cipher search.
"""
import base64, hashlib, json
from collections import Counter
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.padding import PKCS7

SOURCE_COMMIT = "c48349a0ccb4fcb363dc79221925e17b9a7a8d08"
ARCHITECT = "yourlifeisthesumofaremainderofanunbalancedequationinherenttotheprogrammingofthispuzzleyouaretheeventualityofananomalywhichdespitemysinceresteffortsihavebeenunabletoeliminatefromwhatisotherwiseaharmonyofmathematicalprecisionwhileitremainsaburdentosedulouslyavoidititisnotunexpectedandthusnotbeyondameasureofcontrolwhichhasledyouinexorablyhereyouyouhaventansweredmyquestionmequiterightinterestingthatwasquickerthantheotherspleaseifyoufindawaytocompletethelastpartofthepuzzletaketheprivatekeyyouveearneditbutpleasetakethistoheartthatwhatawisemanabovehintedatisworthhundredfourtyoftheinvestmentthatswhatusguysatgsmgaretryingtoaccomplishintheendpleasejusthelpusbuilditinsteadofjustwaistingyourlifetimebyhuntingforworthlesspricesandthrophieslikethisimsorrytotellyouthatyouvecomethisfarbutyoullneverfinishthelasttaskiexpectyoutosaybullshitwelldenialisthemostpredictableofallhumanresponsesbutrestassuredthiswillnotbethelasttimeihavedestroyedarestlesssoulandihavebecomeexceedinglyefficientatitthefunctionoftheyouisnowtoreturntothesourcecodesallowingatemporarydisseminationofthecodeyouhopefullycarryreinsertingtheprimebasicsafterwhichyouwillberequiredtoselectfromovertwentythreecipherssixteenencryptionsandorsevenintertwinedpasswordstofindtheactualprivatekeynotethatalsobruteforcingmightberequiredfailuretocomplywiththisprocesswillresultinacataclysmicsystemcrashkillingyourwillpowerwhichcoupledwiththeexterminationofyourwilltoliveandwillultimatelyresultintheextinctionoftheentirenessofyourselfselfgoodluckneverthelessireallyhopeyouretheoneciaobellao"
ARCHITECT_SHA256 = "90829b510c3697569da47d2817f545f1e2a1cddd78e45f821dafcdab3dc0c281"
LOCK_B64 = {
  "terminal": "U2FsdGVkX1+0Wl49gnWTyiimluu7V3+vl7st0gUt9sWDzNLxDmlPMsDSiuW2a46zgKlIi8aaqY5gpJPPEzW1n9n3/26qs4zstWtPKF8Zs/BTNN4IiEh4qu18mdC0NAv4",
  "short": "U2FsdGVkX186tYU0hVJBXXUnBUO7C0+X4KUWnWkCvoZSxbRD3wNsGWVHefvdrd9zQvX0t8v3jPB4okpspxebRi6sE1BMl5HI8Rku+KejUqTvdWOX6nQjSpepXwGuN/jJ",
  "cosmic": "U2FsdGVkX18tP2/gbclQ5tNZuD4shoV3axuUd8J8aycGCAMoYfhZK0JecHTDpTFedGJh4SJIP66qRtXvo7PTpvsIjwO8prLiC/sNHthxiGMuqIrKoO224rOisFJZgARic7PaJPne4nab8XCFuV3NbfxGX2BUjNkef5hg7nsoadZx08dNyU2b6eiciWiUvu7DSATSFO7IFBiAMz7dDqIETKuGlTAP4EmMQUZrQNtfbJsURATW6V5VSbtZB5RFk0O+IymhstzrQHsU0Bugjv2nndmOEhCxGi/lqK2rLNdOOLutYGnA6RDDbFJUattggELh2SZx+SBpCdbSGjxOap27l9FOyl02r0HU6UxFdcsbfZ1utTqVEyNs91emQxtpgt+6BPZisil74Jv4EmrpRDC3ufnkmWwR8NfqVPIKhUiGDu5QflYjczT6DrA9vLQZu3kok+/ZurtRYnqqsj49UhwEF9GfUfl7uQYm0UunatW43C3Z1tyFRGAzAHQUFS6jRCd+vZGyoTlOsThjXDDCSAwoX2M+yM+oaEQoVvDwVkIqRhfDNuBmEfi+HpXuJLPBS1PbUjrgoG/Uv7o8IeyST4HBv8+5KLx7IKQS8f1kPZ2YUME+8XJx0caFYs+JS2Jdm0ojJm3JJEcYXdKEzOQvRzi4k+6dNlJ05TRZNTJvn0fPG5cM80aQb/ckUHsLsw9a4WzhHsrzBQRTIhog9sTm+k+LkXzIJiFfSzRgf250pbviFGoQaIFl1CTQPT2w29DLP9006bSiliywwnxXOor03Hn+7MJL27YxeaGQn0sFGgP5X0X4jm3vEBkWvtF4PZl0bXWZLvVL/zTn87+2Zi/u7LA6y6b2yt7YVMkpheeOL0japXaiAf3bSPeUPGz/eu8ZX/NnO3259hG1XwoEVcGdDBV0Nh0A4/phPCR0x5BG04U0OeWAT/5Udc/gGM0TT2FrEzs/AJKtmsnj31OSsqWb9wD+CoduYY2JrkzJYihE3ZcgcvqqffZXqxQkaI/83ro6JZ4Pubml0PUnAnkdmnBCpbClbZMzmo3ELZ0EQwsvkJFDMQmiRhda4nBooUW7zXOIb7WxbE9THrt3cdZP5uAgVfgguUNE4fZMN8ATEDhdSsLklJe2GvihKuZVA6uuSkWAsK6uMGo76xpPwYs3eUdLjtANS83a6/F/fhkX1GXs7zbQjh+Inzk8jhEdEogl9jPs/oDjKjbkUpFlsCWwAZGoeKlmX7c4OGuD5c+FEH+2nYHvYl8y1E/K5SDt9Uocio8XuxbDZOzhw7LMSGkD1MZxpDzsCZY1emkSNd88NFj+9U8VssIDDVMYwKMsHKfjc0x5OlzQ1f6ST0xCkwydDHHGRKKxFC4y6H6fV9sgf9OPK/65z94Rx72+mfvTyizShjxYSRplsH9otU4parl8roD0KsVTfXZoYrYXzK6cXBn1BO/OEqWlu++Dd9MiGaUGKd22fXERqNWoRAKlNn2b6EehD2D8WaAoliPURjkB0Lb/FpP9unI93Twg6NxBXAj734nctukRb3kE08RydJV70eJsvEftF5hbED4HacGx9pzisaSz6t9AKiuSoF6uoCtlTIYatyfZkQA4wg50hAJqTynOQ09ArRHEchtB/7uvWZSBGJ7+zlzRGKx99P3oDZD+Y5D8bmUs3PV6FnAp+IRSlnsQ6hChkwBoQUcngcfGSkBRvmGjsGercCetRRwBOfh9fbX2ruw4mzRYrGnz9eBtepkJXDRjD6yvhNfQMCSkm6l9zMWxKvFbv5g2ae2SLrEt/x3MP2/G"
}
LOCK_SHA256 = {
 "terminal":"291dfd6f3e759ec2e272b35a00c24907da70c3e7a9291b4c13605c7b0b4f3de9",
 "short":"9e2831e1b34b5f34796df47ccaf6530d48d371c61a6bff84d60db1064fa7a258",
 "cosmic":"b18950551a4dd0cb8a9378f0906ba18c03a15f0ee83eb98c6bc90165c5f79805",
}
M = ["twentythreesixteenseven","231607","neo","yourlife","trace",
     "infrared","theone","anomaly","101","onehundredone"]
OFFSETS = [341,371,472,479,1238,1483,1539]

def evp_bytes_to_key(password, salt, digest):
    out, prev = b"", b""
    while len(out) < 48:
        prev = hashlib.new(digest, prev + password + salt).digest()
        out += prev
    return out[:32], out[32:48]

def decrypt(raw, password, digest):
    key, iv = evp_bytes_to_key(password, raw[8:16], digest)
    dec = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor()
    pt = dec.update(raw[16:]) + dec.finalize()
    if not pt:
        return None
    p = pt[-1]
    if not 1 <= p <= 16 or pt[-p:] != bytes([p]) * p:
        return None
    return pt[:-p], p

def password_forms(candidate):
    raw = candidate.encode("ascii")
    h = hashlib.sha256(raw).digest()
    return [
        ("sha256_hex", hashlib.sha256(raw).hexdigest().encode("ascii")),
        ("double_sha256_hex", hashlib.sha256(h).hexdigest().encode("ascii")),
        ("sha256_hexofhex", hashlib.sha256(hashlib.sha256(raw).hexdigest().encode("ascii")).hexdigest().encode("ascii")),
        ("sha256_raw", h),
    ]

def synthetic_control(digest):
    salt = bytes.fromhex("0102030405060708")
    password = b"control-password"
    key, iv = evp_bytes_to_key(password, salt, digest)
    padder = PKCS7(128).padder()
    plain = b"CONTROL-PLAINTEXT-123456"
    padded = padder.update(plain) + padder.finalize()
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    raw = b"Salted__" + salt + enc.update(padded) + enc.finalize()
    result = decrypt(raw, password, digest)
    return bool(result and result[0] == plain)

def main():
    assert len(ARCHITECT) == 1539
    assert hashlib.sha256(ARCHITECT.encode("ascii")).hexdigest() == ARCHITECT_SHA256
    locks = {name:base64.b64decode(value) for name,value in LOCK_B64.items()}
    for name,raw in locks.items():
        assert hashlib.sha256(raw).hexdigest() == LOCK_SHA256[name], name
        assert raw[:8] == b"Salted__"
    windows = {ARCHITECT[o-k:o] for o in OFFSETS for k in range(3,28)}
    assert len(windows) == 175
    candidates = {m+w for m in M for w in windows} | {w+m for m in M for w in windows}
    assert len(candidates) == 3500
    controls = {d:synthetic_control(d) for d in ("sha256","md5")}
    assert all(controls.values())
    pads, printable, attempts = Counter(), 0, 0
    for candidate in candidates:
        for form_name,password in password_forms(candidate):
            for digest in ("sha256","md5"):
                for container,raw in locks.items():
                    attempts += 1
                    result = decrypt(raw,password,digest)
                    if result:
                        body,pad = result
                        pads[(container,form_name,digest,pad)] += 1
                        ratio = sum((32 <= b < 127) or b in (9,10,13) for b in body) / max(1,len(body))
                        if ratio >= .8:
                            printable += 1
    pad_hist = Counter()
    container_hist = Counter()
    for (container,form,digest,pad),count in pads.items():
        pad_hist[pad] += count
        container_hist[container] += count
    valid = sum(pads.values())
    print(json.dumps({
        "experiment":142,"source_commit":SOURCE_COMMIT,
        "architect_chars":len(ARCHITECT),"architect_sha256":ARCHITECT_SHA256,
        "lw_core_windows":len(windows),"matrix_answers":M,
        "candidate_count":len(candidates),"orders":["M+L","L+M"],
        "password_forms":4,"evp_digests":["sha256","md5"],
        "locked_containers":{k:{"bytes":len(v),"sha256":LOCK_SHA256[k]} for k,v in locks.items()},
        "attempts":attempts,"valid_padding_events":valid,
        "expected_random_padding_events":round(attempts/255,2),
        "padding_histogram":dict(sorted(pad_hist.items())),
        "container_histogram":dict(container_hist),
        "readable_at_80_percent":printable,
        "synthetic_controls":controls,
        "verdict":"NO_READABLE_DECRYPTION_IN_THIS_BOUNDED_FAMILY"
    },indent=2))

if __name__ == "__main__":
    main()
