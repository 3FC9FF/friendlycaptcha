import requests, time, random, string
from lib.pow import solve
from lib.signal import get_signals



class FriendlyCaptcha:
    def __init__(self):
        self.widget_id = "w_" + "".join(random.choices(string.ascii_letters + string.digits, k=12))
        self.agent_id = "a_" + "".join(random.choices(string.ascii_letters + string.digits, k=12))
        self.sess_id = "".join(random.choices(string.ascii_letters + string.digits, k=12))
        self.ts = int(time.time() * 1000)
        self.client = requests.Session()

    def solve(self):
        r = self.client.get(
            "https://eu.frcapi.com/api/v2/captcha/agent",
            params={
                "origin": "https://friendlycaptcha.com",
                "sess_id": self.sess_id,
                "sess_c": "1",
                "comm_id": self.agent_id,
                "sdk_v": "1.0.0",
                "v": "1",
                "agent_id": self.agent_id,
                "ts": self.ts
            }
        )
        context_base64 = r.text.split('window.SOLVE_CONTEXT_BASE64 = "')[1].split('"')[0]
        context_ts = int(r.text.split('window.SOLVE_CONTEXT_TIMESTAMP = ')[1].split(';')[0])
        context_nonce = int(r.text.split('window.SOLVE_CONTEXT_NONCE = ')[1].split(';')[0])
        widget_announce = int(time.time() * 1000)
        headers = {
            "Host": "eu.frcapi.com",
            "Connection": "keep-alive",
            "sec-ch-ua-platform": "\"Windows\"",
            "frc-agent-load": str(int(time.time() * 1000)),
            "frc-solve-context-version": "1",
            "frc-resend-count": "0",
            "frc-solve-context-nonce": str(context_nonce),
            "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Google Chrome\";v=\"157\", \"Chromium\";v=\"157\"",
            "sec-ch-ua-mobile": "?0",
            "frc-agent-id": self.agent_id,
            "frc-sdk": "friendly-captcha-sdk@1.0.0",
            "frc-lib": "friendly-captcha-lib@1.4.2",
            "frc-rseq": "1",
            "content-type": "application/json",
            "frc-p-rseq": "1",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/157.0.0.0 Safari/537.36",
            "Accept": "*/*",
            "Origin": "https://eu.frcapi.com",
            "Sec-Fetch-Site": "same-origin",
            "Sec-Fetch-Mode": "cors",
            "Sec-Fetch-Dest": "empty",
            "Accept-Encoding": "gzip, deflate, br, zstd",
            "Accept-Language": "ja,en-US;q=0.9,en;q=0.8"
        }
        r = self.client.post(
            "https://eu.frcapi.com/api/v2/captcha/activate",
            json={
                "sitekey": "FCMGEMUD2LR7ICLH",
                "widget_id": self.agent_id,
                "widget_announce": widget_announce,
                "ts": int(time.time() * 1000),
                "signals": get_signals(context_nonce, self.widget_id, self.sess_id),
                "solve_context": context_base64,
                "guard_context": ""
            },
            headers=headers
        ).json()
        # print(r)
        activation = r["data"]["activation"]
        r = self.client.post(
            "https://eu.frcapi.com/api/v2/captcha/quote",
            json={
                "sitekey": "FCMGEMUD2LR7ICLH",
                "widget_id": self.widget_id,
                "widget_announce": widget_announce,
                "ts": int(time.time() * 1000),
                "signals": get_signals(context_nonce, self.widget_id, self.sess_id),
                "solve_context": context_base64,
                "activation": activation
            },
            headers=headers
        ).json()
        # print(r)
        quote = r["data"]["quote"]
        r = self.client.post(
            "https://eu.frcapi.com/api/v2/captcha/redeem",
            json={
                "sitekey": "FCMGEMUD2LR7ICLH",
                "solve_context": context_base64,
                "activation": activation,
                "quote": quote,
                "payment": { 
                    "entries": [
                        {
                            "solve_context": context_base64,
                            "submissions": [solve(context_nonce, context_ts)]
                        }
                    ]
                },
                "signals": get_signals(context_nonce, self.widget_id, self.sess_id),
                "widget_id": self.widget_id,
                "solve_duration_wall": 1,
                "solve_duration_accumulated": 0,
                "ts": int(time.time() * 1000),
            }
        )
        print(r.json())
        if r.json()["success"] == True:
            return r.json()["data"]["redeem_token"]
        else:
            return None


if __name__ == "__main__":
    fc = FriendlyCaptcha()
    fc.solve()