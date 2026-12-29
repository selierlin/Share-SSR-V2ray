# 节点延迟参考

[在线看板](https://selierlin.github.io/Share-SSR-V2ray/latency/) · [项目首页](https://github.com/selierlin/Share-SSR-V2ray)

- 最近探测：2026-12-29 15:27:26（UTC+8）
- 探测线路：广州移动
- 测试方式：clash-speedtest fast，每节点向 `dl.google.com` 发起 6 次 HEAD 请求
- 总体可达：128 / 186

> 仅反映延迟与可达性，不代表下载速度、流媒体解锁能力或长期稳定性。此文件由 `scripts/update_latency.py` 手动更新。

## 机场概览

| 机场 | 可达/测试 | 可达率 | 最低 | 中位延迟 | 最高 |
|---|---:|---:|---:|---:|---:|
| 良心云 | 10/13 | 76.9% | 146ms | 202ms | 240ms |
| 飞鸟云 | 12/63 | 19.0% | 142ms | 221ms | 464ms |
| 比特云 | 44/45 | 97.8% | 181ms | 266ms | 845ms |
| 小强云（XQ-Network） | 13/14 | 92.9% | 165ms | 271ms | 426ms |
| 忍者云（RenzheCloud） | 49/49 | 100.0% | 173ms | 277ms | 467ms |
| 澜云官网 | 0/1 | 0.0% | — | — | — |
| 白羊座 | 0/1 | 0.0% | — | — | — |

## 节点明细

<details>
<summary>良心云 · 可用 10 / 13</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 🇭🇰香港高速03\|BGP\|CMCU | Vless | 146ms |
| 🇭🇰香港高速02\|BGP\|CMCU | Vless | 156ms |
| 🇸🇬新加坡高速02\|BGP\|CTCUCM | Vless | 175ms |
| 🇯🇵日本高速03\|BGP\|CTCUCM | Vless | 190ms |
| 🇯🇵日本高速04\|BGP\|CTCUCM | Vless | 194ms |
| 🇯🇵日本高速01\|BGP\|CTCUCM | Vless | 210ms |
| 🇸🇬新加坡高速04\|BGP\|CTCUCM | Vless | 211ms |
| 🇸🇬新加坡高速03\|BGP\|CTCUCM | Vless | 220ms |
| 🇸🇬新加坡高速01\|BGP\|CTCUCM | Vless | 225ms |
| 🇯🇵日本高速02\|BGP\|CTCUCM | Vless | 240ms |
| 🇨🇳台湾高速02\|BGP\|流媒体 | Vless | 不可达 |
| 🇸🇬新加坡高速06\|BGP\|CTCU | Vless | 不可达 |
| 🇺🇸美国高速01\|CTCU\|0.1x | Vless | 不可达 |

</details>

<details>
<summary>飞鸟云 · 可用 12 / 63</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 新加坡01 | Hysteria2 | 142ms |
| 台湾04家宽 | Hysteria2 | 153ms |
| 美国01-hy2 | Hysteria2 | 180ms |
| 台湾7家宽 | Hysteria2 | 185ms |
| 台湾3家宽，网络需要支持UDP，节点全红，请重启路由器或者用手机流量 | Hysteria2 | 187ms |
| 台湾05家宽 | Hysteria2 | 209ms |
| 日本04 | Hysteria2 | 233ms |
| 台湾03家宽 | Hysteria2 | 258ms |
| 美国01 | Hysteria2 | 298ms |
| 美国09 | Hysteria2 | 313ms |
| 日本15 | Hysteria2 | 319ms |
| 日本02 | Hysteria2 | 464ms |
| VLESS-新加坡01 | Vless | 不可达 |
| VLESS-新加坡02 | Vless | 不可达 |
| VLESS-新加坡03 | Vless | 不可达 |
| VLESS-新加坡04 | Vless | 不可达 |
| VLESS-新加坡05 | Vless | 不可达 |
| VLESS-新加坡06 | Vless | 不可达 |
| VLESS-新加坡07 | Vless | 不可达 |
| VLESS-日本01 | Vless | 不可达 |
| VLESS-日本02 | Vless | 不可达 |
| VLESS-日本03 | Vless | 不可达 |
| VLESS-日本04 | Vless | 不可达 |
| VLESS-日本05 | Vless | 不可达 |
| VLESS-日本06 | Vless | 不可达 |
| VLESS-美国01 | Vless | 不可达 |
| VLESS-美国02 | Vless | 不可达 |
| VLESS-美国03 | Vless | 不可达 |
| VLESS-美国04 | Vless | 不可达 |
| VLESS-美国05 | Vless | 不可达 |
| VLESS-美国06 | Vless | 不可达 |
| VLESS-美国07 | Vless | 不可达 |
| VLESS-美国08 | Vless | 不可达 |
| VLESS-美国09 | Vless | 不可达 |
| VMess-新加坡01 | Vmess | 不可达 |
| VMess-新加坡02 | Vmess | 不可达 |
| VMess-新加坡03 | Vmess | 不可达 |
| VMess-新加坡04 | Vmess | 不可达 |
| VMess-新加坡05 | Vmess | 不可达 |
| VMess-新加坡06 | Vmess | 不可达 |
| VMess-日本01 | Vmess | 不可达 |
| VMess-日本02 | Vmess | 不可达 |
| VMess-日本03 | Vmess | 不可达 |
| VMess-美国01 | Vmess | 不可达 |
| VMess-美国02 | Vmess | 不可达 |
| VMess-美国03 | Vmess | 不可达 |
| VMess-美国04 | Vmess | 不可达 |
| 台湾01家宽 | Hysteria2 | 不可达 |
| 台湾4家宽 | Hysteria2 | 不可达 |
| 台湾5家宽 | Hysteria2 | 不可达 |
| 新加坡02 | Hysteria2 | 不可达 |
| 新加坡03 | Hysteria2 | 不可达 |
| 新加坡04 | Hysteria2 | 不可达 |
| 新加坡05 | Hysteria2 | 不可达 |
| 新加坡07 | Hysteria2 | 不可达 |
| 新加坡10 | Hysteria2 | 不可达 |
| 日本01 | Hysteria2 | 不可达 |
| 日本03 | Hysteria2 | 不可达 |
| 日本07 | Hysteria2 | 不可达 |
| 美国02 | Hysteria2 | 不可达 |
| 美国03 | Hysteria2 | 不可达 |
| 美国04 | Hysteria2 | 不可达 |
| 美国05 | Hysteria2 | 不可达 |

</details>

<details>
<summary>比特云 · 可用 44 / 45</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 🇹🇼 台湾 04 | Shadowsocks | 181ms |
| 🇹🇼 台湾 03 | Shadowsocks | 183ms |
| 🇹🇼 台湾 02 | Shadowsocks | 201ms |
| 🇯🇵 日本 03 | Shadowsocks | 203ms |
| 🇭🇰 香港 08 | Shadowsocks | 204ms |
| 🇹🇼 台湾 01 | Shadowsocks | 205ms |
| 🇭🇰 香港 09 | Shadowsocks | 206ms |
| 🇹🇼 专线台湾 02 倍率3 | Shadowsocks | 206ms |
| 🇭🇰 香港 10 | Shadowsocks | 207ms |
| 🇭🇰 香港 05 | Shadowsocks | 209ms |
| 🇯🇵 日本 01 | Shadowsocks | 211ms |
| 🇭🇰 香港 07 | Shadowsocks | 212ms |
| 🇭🇰 香港 04 | Shadowsocks | 213ms |
| 🇭🇰 香港 03 | Shadowsocks | 216ms |
| 🇭🇰 香港 06 | Shadowsocks | 217ms |
| 🇯🇵 专线日本 01 倍率3 | Shadowsocks | 222ms |
| 🇯🇵 专线日本 02 倍率3 | Shadowsocks | 222ms |
| 🇹🇼 专线台湾 01 倍率3 | Shadowsocks | 236ms |
| 🇯🇵 日本 02 | Shadowsocks | 251ms |
| 🇯🇵 日本 04 | Shadowsocks | 255ms |
| 🇭🇰 专线香港 02 倍率3 | Shadowsocks | 264ms |
| 🇭🇰 专线香港 04 倍率3 | Shadowsocks | 264ms |
| 🇭🇰 香港 01 | Shadowsocks | 269ms |
| 🇭🇰 专线香港 01 倍率3 | Shadowsocks | 270ms |
| 🇭🇰 香港 02 | Shadowsocks | 270ms |
| 🇰🇷 韩国 03 | Shadowsocks | 270ms |
| 🇭🇰 专线香港 05 倍率3 | Shadowsocks | 280ms |
| 🇰🇷 专线韩国 02 倍率3 | Shadowsocks | 283ms |
| 🇭🇰 专线香港 03 倍率3 | Shadowsocks | 285ms |
| 🇰🇷 韩国 04 | Shadowsocks | 286ms |
| 🇰🇷 专线韩国 01 倍率3 | Shadowsocks | 288ms |
| 🇰🇷 韩国 02 | Shadowsocks | 299ms |
| 🇺🇸 美国 04 | Shadowsocks | 303ms |
| 🇰🇷 韩国 01 | Shadowsocks | 307ms |
| 🇺🇸 专线美国 02 倍率3 | Shadowsocks | 311ms |
| 🇺🇸 美国 01 | Shadowsocks | 313ms |
| 🇺🇸 美国 02 | Shadowsocks | 321ms |
| 🇺🇸 专线美国 01 倍率3 | Shadowsocks | 329ms |
| 🇺🇸 美国 03 | Shadowsocks | 329ms |
| 🇸🇬 专线新加坡 02 倍率3 | Shadowsocks | 365ms |
| 🇸🇬 专线新加坡 01 倍率3 | Shadowsocks | 405ms |
| 🇸🇬 新加坡 03 | Shadowsocks | 524ms |
| 🇸🇬 新加坡 04 | Shadowsocks | 622ms |
| 🇸🇬 新加坡 01 | Shadowsocks | 845ms |
| 🇸🇬 新加坡 02 | Shadowsocks | 不可达 |

</details>

<details>
<summary>小强云（XQ-Network） · 可用 13 / 14</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 🇭🇰 香港02丨中转 1.0x | Trojan | 165ms |
| 🇭🇰 香港01丨中转 1.0x | Trojan | 176ms |
| 🇭🇰 香港03丨中转 1.0x | Trojan | 178ms |
| 🇸🇬 新加坡01丨中转 1.0x | Trojan | 178ms |
| 🇨🇳 台湾01丨中转 1.0x | Trojan | 212ms |
| 🇨🇳 台湾02丨中转 1.0x | Trojan | 253ms |
| 🇯🇵 日本02丨中转 1.0x | Trojan | 271ms |
| 🇸🇬 新加坡02丨中转 1.0x | Trojan | 281ms |
| 🇯🇵 日本01丨中转 1.0x | Trojan | 294ms |
| 🇰🇷 韩国01丨中转 1.0x | Trojan | 344ms |
| 🇰🇷 韩国02丨中转 1.0x | Trojan | 368ms |
| 🇹🇷 土耳其丨中转 2.0x | Trojan | 391ms |
| 🇺🇸 美国01丨中转 1.0x | Trojan | 426ms |
| 🇺🇸 美国02丨中转 1.0x | Trojan | 不可达 |

</details>

<details>
<summary>忍者云（RenzheCloud） · 可用 49 / 49</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 台湾\|TW\|05 | AnyTLS | 173ms |
| 台湾\|TW\|02 | AnyTLS | 177ms |
| 台湾\|TW\|03 | AnyTLS | 182ms |
| 台湾\|TW\|06 | AnyTLS | 186ms |
| 台湾\|TW\|04 | AnyTLS | 187ms |
| 台湾\|TW\|01 | AnyTLS | 197ms |
| 日本\|JP\|10 | AnyTLS | 214ms |
| 香港\|HK\|01 | AnyTLS | 229ms |
| 香港\|HK\|02 | AnyTLS | 231ms |
| 香港\|HK\|03 | AnyTLS | 231ms |
| 日本\|JP\|09 | AnyTLS | 234ms |
| 新加坡\|SG\|10 | AnyTLS | 235ms |
| 新加坡\|SG\|01 | AnyTLS | 239ms |
| 香港\|HK\|06 | AnyTLS | 247ms |
| 香港\|HK\|09 | AnyTLS | 248ms |
| 香港\|HK\|08 | AnyTLS | 249ms |
| 日本\|JP\|07 | AnyTLS | 250ms |
| 香港\|HK\|05 | AnyTLS | 251ms |
| 香港\|HK\|10 | AnyTLS | 255ms |
| 新加坡\|SG\|02 | AnyTLS | 257ms |
| 新加坡\|SG\|09 | AnyTLS | 259ms |
| 香港\|HK\|04 | AnyTLS | 261ms |
| 香港\|HK\|07 | AnyTLS | 268ms |
| 新加坡\|SG\|07 | AnyTLS | 276ms |
| 新加坡\|SG\|03 | AnyTLS | 277ms |
| 新加坡\|SG\|05 | AnyTLS | 277ms |
| 韩国\|KR\|01 | AnyTLS | 278ms |
| 新加坡\|SG\|04 | AnyTLS | 279ms |
| 新加坡\|SG\|06 | AnyTLS | 283ms |
| 新加坡\|SG\|08 | AnyTLS | 289ms |
| 日本\|JP\|05 | AnyTLS | 293ms |
| 日本\|JP\|01 | AnyTLS | 308ms |
| 日本\|JP\|02 | AnyTLS | 323ms |
| 日本\|JP\|08 | AnyTLS | 330ms |
| 美国\|US\|06 | AnyTLS | 330ms |
| 美国\|US\|08 | AnyTLS | 337ms |
| 美国\|US\|10 | AnyTLS | 337ms |
| 美国\|US\|01 | AnyTLS | 342ms |
| 美国\|US\|02 | AnyTLS | 346ms |
| 日本\|JP\|03 | AnyTLS | 348ms |
| 美国\|US\|04 | AnyTLS | 348ms |
| 美国\|US\|07 | AnyTLS | 349ms |
| 美国\|US\|09 | AnyTLS | 355ms |
| 英国\|UK\|01 | AnyTLS | 355ms |
| 日本\|JP\|06 | AnyTLS | 357ms |
| 美国\|US\|03 | AnyTLS | 363ms |
| 美国\|US\|05 | AnyTLS | 374ms |
| 日本\|JP\|04 | AnyTLS | 453ms |
| 澳大利亚\|AU\|01 | AnyTLS | 467ms |

</details>

<details>
<summary>澜云官网 · 可用 0 / 1</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 香港 HK V1 | Vless | 不可达 |

</details>

<details>
<summary>白羊座 · 可用 0 / 1</summary>

| 节点 | 协议 | 延迟 |
|---|---:|---:|
| 您的服务已到期 | Shadowsocks | 不可达 |

</details>

