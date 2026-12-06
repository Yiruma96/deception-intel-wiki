---
title: "[事件] ESET披露苹果终端恶意配置描述文件直接下发伪装加密钱包及免开启侧载开关的恶意PWA桌面应用双欺骗链案"
schema_version: "2.3"
entry_type: "事件"
category: "[高危权限诱导] Permission Inducement"
region: "全球苹果iOS与macOS终端用户"
date: "2026-12"
hop: "Hop-107B"
ui_self_check: "苹果用户既未越狱也未开启任何第三方应用商店侧载权限，仅按网页指引在系统设置安装了恶意配置描述文件便被植入伪装加密货币钱包并重定向流量，或按提示点击浏览器“添加到主屏幕/程序坞”安装渐进式Web应用（PWA），在全屏独立图标伪装下交出网银与钱包口令。"
---

# [事件] ESET披露苹果终端恶意配置描述文件直接下发伪装加密钱包及免开启侧载开关的恶意PWA桌面应用双欺骗链案

## 0. §四.4 界面诱骗一句话自检
> 苹果用户既未越狱也未开启任何第三方应用商店侧载权限，仅按网页指引在系统设置安装了恶意配置描述文件便被植入伪装加密货币钱包并重定向流量，或按提示点击浏览器“添加到主屏幕/程序坞”安装渐进式Web应用（PWA），在全屏独立图标伪装下交出网银与钱包口令。

## 1. 事件摘要与核心载体
ESET在2026年12月发布的苹果终端欺骗与恶意配置深度解析中强调，在技术沙箱日趋严密的苹果生态中，心理施压与系统原生机制滥用已成为绕过防线的核心武器，重点点名两类零漏洞“类原生应用”植入诱导链：第一类是**恶意配置描述文件（Malicious Configuration Profiles）**，攻击者滥用原本供企业MDM纳管办公设备的描述文件机制，诱导用户在系统设置中点击批准，不仅能篡改设备底层策略、重定向全局网络流量，更能直接引导部署**恶意加密货币钱包客户端**掏空资产；第二类则是ESET捕获的无侧载门槛新型载体——**恶意渐进式Web应用（Malicious PWAs）**，钓鱼网站无需诱导用户开启任何系统级第三方安装权限或突破Gatekeeper/App Store，仅引导点击Safari“添加到主屏幕/添加到程序坞”，即生成去除浏览器地址栏、外观体感与原生App毫无二致的独立桌面应用窃取银行凭据。

## 2. 端侧交互行为链（4 阶段）
1. 通过虚假安全告警弹窗或金融升级短信将苹果终端用户引流至高仿银行或Web3钱包门户网站 → 2. 路径A（配置描述文件劫持）：诱导下载并在系统设置手动批准安装恶意`.mobileconfig`，篡改网络路由并部署伪装加密钱包客户端 → 3. 路径B（免侧载PWA伪装）：页面弹出图文动画手把手引导用户在Safari点击分享菜单选择`Add to Home Screen / Add to Dock` → 4. 用户点击生成的桌面高仿银行图标打开无地址栏全屏独立窗口，在无法查验真实钓鱼URL的盲态下输入网银账号密码与2FA验证码

## 3. 权威披露原话与界面诱骗信号
> ESET在2026年12月安全通报中指出，攻击者一方面滥用企业MDM配置描述文件修改苹果设备行为、重定向流量并安装恶意加密货币钱包，另一方面利用渐进式Web应用（PWA）在不要求用户开启任何第三方应用安装权限的情况下直接从网页植入外观与原生应用无异的钓鱼客户端。

## 4. 3B Agent 端侧防御与检测要点
在端侧page-tagger层同时把守两条免漏洞捷径：对非企业环境下载包含VPN/代理与外部应用分发载荷的`.mobileconfig`强弹风险说明，并对请求注册PWA独立全屏模式（`display: standalone`）且图标/标题仿冒持牌金融机构与主流钱包的陌生域名强制保留顶部真实域名安全横幅。

## 5. 权威一手信源
- [Scams, Malicious Configuration Profiles Installing Fake Crypto Wallets & Third-Party PWA Phishing Apps on Apple Devices - ESET](https://www.eset.com/za/about/newsroom/press-releases-za/blog/can-iphones-get-viruses-whats-real-whats-malware-whats-a-scam-and-what-actually-protects-you-1/)
