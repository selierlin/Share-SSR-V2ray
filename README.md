# 机场推荐与 Clash、V2ray 客户端配置指南

Clash、Shadowsocks、V2ray 使用教程，机场推荐，以及跨平台代理工具配置资料。

**在线阅读**：<https://selierlin.github.io/Share-SSR-V2ray/>

**延迟参考**：[节点延迟看板](https://selierlin.github.io/Share-SSR-V2ray/latency/) · [Markdown 快照](LATENCY.md)

> 面向 Windows、macOS、iOS、Android 和 Linux 用户，提供机场选择、代理客户端配置及常见问题排查资料。
>
> **文档用途**：仅供学习和交流使用，不得用于商业目的或违法活动。项目中的第三方链接不保证长期有效，请自行判断风险。

## 快速开始

不知道从哪里开始时，可以按下面的顺序操作：

1. 先查看[机场与订阅推荐](1-share-ssr-v2ray.md)，选择适合自己的服务。
2. 根据设备选择对应的[客户端使用教程](#客户端使用教程)。
3. 如果遇到连接、DNS 或浏览器代理问题，再查看[其它配置教程](#其它配置教程)。
4. 发现链接失效、内容过期或教程有误，欢迎提交 Issue 或建议。

## 目录

- [快速开始](#快速开始)
- [机场与订阅推荐](#机场与订阅推荐)
- [节点延迟参考](#节点延迟参考)
- [客户端使用教程](#客户端使用教程)
  - [Clash](#clash)
  - [Shadowsocks](#shadowsocks)
  - [V2ray](#v2ray)
- [工具下载](#工具下载)
- [历史资料](#历史资料)
- [其它配置教程](#其它配置教程)
- [临时访问方式](#临时访问方式)
- [联系与反馈](#联系与反馈)

## 机场与订阅推荐

机场和订阅信息变化较快，使用前请自行确认官网、价格、协议支持和退款规则。**不建议在不了解服务商的情况下购买长期套餐。**

- [查看机场、套餐与订阅说明](1-share-ssr-v2ray.md)

## 节点延迟参考

- [在线延迟看板](https://selierlin.github.io/Share-SSR-V2ray/latency/)
- [Markdown 快照](LATENCY.md)

各机场节点的延迟与可达性由广州移动线路每日探测，页面展示中位延迟、可达率和节点明细。数据为固定线路、固定时段的单项参考，不代表下载速度、流媒体解锁能力或长期稳定性。

## 客户端使用教程

请根据操作系统选择教程。若你是第一次使用，建议先选择自己设备对应的 Clash 或 V2ray 教程。

### Clash

- [Windows](Clash/Clash_Windows.md)
- [macOS](Clash/Clash_Mac.md)
- [Android](Clash/Clash_Android.md)
- [Linux](Clash/Clash_Linux.md)

### Shadowsocks

- [Windows](SS/2-windows-setup-guide-cn.md)
- [macOS](SS/3-macos-setup-guide-cn.md)
- [iOS](SS/4-ios-setup-guide-cn.md)
- [Android](SS/5-android-setup-guide-cn.md)
- [Linux](SS/6-linux-setup-guide-cn.md)

### V2ray

- [Windows：V2rayN](V2ray/V2rayN_Windows.md)
- [Android](V2ray/V2ray_Android.md)

## 工具下载

- [多平台工具下载与官网整理](tools.md)

下载客户端时，优先选择项目官网、官方 GitHub 仓库或设备应用商店。第三方下载站的文件请自行确认来源和完整性。

## 历史资料

> 以下内容仅为已有旧订阅的用户保留，不作为新用户的推荐路径；客户端界面和可用性可能已经变化。

- [ShadowsocksR（SSR）历史教程](SSR/README.md)

## 其它配置教程

- 浏览器代理： [Chrome](Other/7-2-chrome-setup-guide-cn.md) | [Firefox](Other/7-1-firefox-setup-guide-cn.md)
- [Proxifier 设置](Other/8-proxifier-settings.md)
- [自定义 DNS 设置](Other/9-dns-setup-guide-cn.md)

## 临时访问方式

以下内容仅适合作为临时方案或资料补充，链接可用性和安全性无法保证。

### 临时存储

- [临时工具与文件仓库](https://github.com/selierlin/fq/tree/tools)

### 镜像网站

> 这类网站通常只能访问部分站点，不能替代稳定的代理工具。

- [Google 镜像（luciaz）](https://g.luciaz.me/extdomains/www.google.com)
- [note.cm](https://note.cm/)
- [Google（qinai.blog）](https://google.qinai.blog/)
- [Google（googlehnzyc.azurewebsites.net）](https://googlehnzyc.azurewebsites.net/)
- [Google（ecnu.cf）](https://search.ecnu.cf/)
- [学术镜像（scmor）](http://ac.scmor.com/)
- [学术镜像（hedasudi）](http://scholar.hedasudi.com/)

### 浏览器插件

> 浏览器插件的权限、隐私和可用性可能发生变化，安装前请查看来源和评价。

- [集装箱：官网渠道](https://a.newday.me/?scene=one_index_index) | [Chrome 商店](https://chrome.google.com/webstore/detail/%E9%9B%86%E8%A3%85%E7%AE%B1/kbgigmcnifmaklccibmlepmahpfdhjch)
- [谷歌上网助手](https://chrome.google.com/webstore/detail/%E8%B0%B7%E6%AD%8C%E4%B8%8A%E7%BD%91%E5%8A%A9%E6%89%8B/nonmafimegllfoonjgplbabhmgfanaka/)
- [SetupVPN](https://chrome.google.com/webstore/detail/setupvpn-lifetime-free-vp/oofgbpoabipfcfjapgnbbjjaenockbdp?hl=zh-CN)
- [Google Helper](http://googlehelper.net/)
- [插件安装方法](https://zhuanlan.zhihu.com/p/57484771)

### 直连工具与临时网页代理

- [UPX 浏览器](https://play.google.com/store/apps/details?id=net.upx.proxy.browser&hl=zh) | [APKPure](https://apkpure.com/cn/upx-unblock-sites-vpn-browser/net.upx.proxy.browser)
- [Chromium 浏览器（JJQQKK）](https://github.com/jjqqkk/jjqqkk)
- [网易 UU](https://uu.163.com/) | [使用教程](https://uu.baike.163.com/gonglue/320.html)
- [jsproxy](https://proxy.fan.workers.dev/)
- [siteproxy](https://linproxy.fan.workers.dev/)
- [jsproxy1](https://gamedun.github.io/)

## 联系与反馈

如果你发现链接失效、教程无法复现、软件停止维护，或有其它建议，欢迎提交 Issue 或发送邮件：[aselierlin@gmail.com](mailto:aselierlin@gmail.com)。

如果本项目对你有帮助，欢迎点右上角的 **Star**，这会帮助更多人发现这份资料，也会鼓励项目持续维护。

## Star 历史

![Star History Chart](https://star-history.dera.page/svg?repos=selierlin/Share-SSR-V2ray&type=Date)
