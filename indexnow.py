import json
import urllib.request

# ===================== 配置区，改成你自己的 =====================
host = "ladderer.com"
key = "5f251c36aac34270bc31ad072f50fb2b"
key_location = f"https://{host}/{key}.txt"
url_list = [
    "https://ladderer.com/",
    "https://ladderer.com/topics/basics/",
    "https://ladderer.com/topics/ecosystem/",
    "https://ladderer.com/topics/practice/",
    "https://ladderer.com/topics/safety/",
    "https://ladderer.com/topics/next-steps/",
    "https://ladderer.com/topics/connection-tests/",
    "https://ladderer.com/articles/what-is-network-proxy/",
    "https://ladderer.com/articles/proxy-vpn-tor/",
    "https://ladderer.com/articles/internet-access-risks/",
    "https://ladderer.com/articles/proxy-ecosystem/",
    "https://ladderer.com/articles/protocols/",
    "https://ladderer.com/articles/clash-family/",
    "https://ladderer.com/articles/v2ray-xray/",
    "https://ladderer.com/articles/config-subscriptions/",
    "https://ladderer.com/articles/troubleshooting/",
    "https://ladderer.com/articles/tool-security/",
    "https://ladderer.com/articles/privacy-boundaries/",
    "https://ladderer.com/articles/choosing-proxy-service/",
    "https://ladderer.com/articles/speed-test/",
    "https://ladderer.com/articles/subscription-billing/",
    "https://ladderer.com/articles/subscription-leak/",
    "https://ladderer.com/articles/subscription-updates-node-fails/",
    "https://ladderer.com/articles/verify-app-proxy/",
    "https://ladderer.com/articles/node-entry-exit-ip/",
    "https://ladderer.com/articles/report-connection-problem/",
    "https://ladderer.com/articles/curl-http-proxy-test/",
    "https://ladderer.com/articles/curl-socks5-proxy-test/",
    "https://ladderer.com/articles/compare-direct-proxy/",
    "https://ladderer.com/articles/find-proxy-listening-port/",
    "https://ladderer.com/articles/connection-refused/",
    "https://ladderer.com/articles/dns-tcp-tls-timeout/",
    "https://ladderer.com/articles/https-certificate-errors/",
    "https://ladderer.com/articles/browser-terminal-egress/",
    "https://ladderer.com/articles/curl-proxy-environment-variables/",
    "https://ladderer.com/about/",
	"https://ladderer.com/articles/curl-no-proxy/",
	"https://ladderer.com/articles/http-connect-response/",
	"https://ladderer.com/articles/network-test-record/",
	"https://ladderer.com/articles/check-client-package-version/"
]
# ==============================================================

payload = {
    "host": host,
    "key": key,
    "keyLocation": key_location,
    "urlList": url_list
}
data = json.dumps(payload).encode("utf-8")
req = urllib.request.Request(
    url="https://api.indexnow.org/indexnow",
    data=data,
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        print(f"✅ 响应码: {resp.getcode()}")
        print("返回内容：", resp.read().decode("utf-8"))
except Exception as e:
    print(f"❌ 请求失败: {e}")
