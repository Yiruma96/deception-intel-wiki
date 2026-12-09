# [事件] CookieMiner伪装加密交易辅助软件诱导运行窃取交易所会话与手机备份短信案

* **攻击类型**：高危权限诱导 · macOS 恶意脚本运行诱导 + Keychain 钥匙串授权窃密 + 浏览器交易所 Cookie 与本地 iTunes 备份短信协同绕过 MFA 盗币 + 隐蔽 CPU 挖矿
* **活跃时间与地区**：2019 年 1 月 31 日由 Palo Alto Networks Unit 42 披露（源自 `OSX.DarthMiner`） · 全球 macOS 加密货币投资与交易人群 · 原文披露主矿工地址在 Maruru 矿池（`koto-pool.work`）位居算力前列，未披露具体受害主机数与涉案金额
* **涉事软件与样本**：恶意家族（CookieMiner，演化自 `OSX.DarthMiner`）；阶段脚本与持久化载荷（`uploadminer.sh` `c65e65207f6f9f8df05e02c893de5b3c04825ac67bec391f0b212f4f33a31e80`、`harmlesslittlecode.py` `485c2301409a238affc713305dc1a465afa9a33696d58e8a84e881a552b82b06`、`OAZG` `27ccebdda20264b93a37103f3076f6678c3446a2c2bfd8a73111dbc8c7eeeb71`、`com.apple.rig2.plist` `91b3f5e5d3b4e669a49d9c4fc044d0025cabb8ebb08f8d1839b887156ae0d6dd`、`com.proxy.initialize.plist` `cdb2fb9c8e84f0140824403ec32a2431fb357cd0f184c1790152834cc3ad3c1b`、`xmrig2` `ede858683267c61e710e367993f5e589fcb4b4b57b09d023a67ea63084c54a05`）；目标交易所与钱包站点（Binance、Coinbase、Poloniex、Bittrex、Bitstamp、MyEtherWallet 及域名含 `blockchain` 的站点如 `www.blockchain[.]com`）；C2 与外传节点（`46.226.108[.]171:8000` 运行 `curldrop` 文件上传服务、`hxxps://ptpb[.]pw/OAZG` 分发混淆后 `EmPyre` 后门）；矿池与地址（Maruru 矿池 `koto-pool.work`、Koto 钱包地址 `k1GqvkK7QYEfMj3JPHieBo1m7FUkTowdq6H`）；涉及敏感权限与数据目录（macOS Keychain `Chrome` 通用密码授权、`~/Library/Cookies/Cookies.binarycookies`、Chrome `Login Data`/`Web Data`、本地 iTunes iPhone 备份短信 `SMSFILE`、LaunchAgents 持久化）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：脚本落地与执行切入

* **行为序列与强迫交互**：
  1. 攻击者面向 macOS 加密货币交易者投递并触发初始 Shell 脚本 `uploadminer.sh`（Unit 42 报告未具体披露前端社会工程诱骗载体的外观细节）。
  2. 脚本启动后先检查 Safari 浏览器本地 Cookie 存储文件，确认是否存在主流交易所会话痕迹，一旦命中立即将 `Cookies.binarycookies` 打包为 `interestingsafaricookies.zip`，通过 HTTP 上传至远程 `curldrop` 服务 `46.226.108[.]171:8000`，同时向 `ptpb[.]pw/OAZG` 拉取后续 Python 控制脚本。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 1 实景（报告原图）：uploadminer.sh 检出 coinbase/binance 痕迹并外传 Safari Cookie 与拉取 OAZG 载荷](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--8dfcdf096e_03082262.png)

#### 阶段 2：诱导放行钥匙串授权与解密浏览器凭据

* **行为序列与强迫交互**：
  1. 恶意链条下载并执行 Python 窃密脚本 `harmlesslittlecode.py`，定位受害者 macOS 用户目录下 Google Chrome 的本地凭据数据库（`Login Data` 与 `Web Data`）。
  2. 脚本调用 macOS 系统命令 `security find-generic-password -wa 'Chrome'` 查询 Chrome 安全存储密钥，触发系统级 Keychain 访问授权确认框；若受害者点击允许，木马即可拿到解密密钥，反之则记录拒绝状态并退出该分支。
  3. 取得密钥后，脚本复用开源 Chromium 解密逻辑，批量还原 Chrome 中保存的网站登录用户名、明文密码及对应 URL，并按卡号前缀识别提取 Visa、Mastercard、American Express 与 Discover 信用卡持卡人姓名、卡号及有效期。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：harmlesslittlecode.py 调用系统 security 命令请求 Chrome 钥匙串密钥](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--8dfcdf096e_33a80bb7.png)

![阶段 2 实景（报告原图）：解密还原 Chrome 存储的各大发卡行信用卡明文信息](../../../../assets/report_screenshots/p1_perm/unit42-paloaltonetworks--8dfcdf096e_9ccf7b5b.png)

#### 阶段 3：搜刮钱包私钥与 iTunes 本地手机备份短信

* **行为序列与强迫交互**：
  1. 除浏览器数据外，CookieMiner 同步遍历系统收集本地加密货币钱包相关文件路径（通常包含私钥文件）并上报远程服务器，等待 C2 下发定向文件回传指令。
  2. 若受害者曾通过数据线或 Wi-Fi 使用 iTunes 将 iPhone 备份至该 Mac，木马还会从本地备份目录中提取 iPhone 短信记录（`SMSFILE`）并一并窃取。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：组合要素击穿 MFA 盗币、远控驻留与 CPU 挖矿

* **行为序列与强迫交互**：
  1. **拼凑三要素绕过双因素认证**：攻击者将窃得的登录账号密码、交易所认证 Cookie 与 iPhone 备份短信记录组合使用——借助有效认证 Cookie 欺骗交易所将其识别为已认证可信主机，规避异地登录风控告警，并结合备份短信辅助突破多因素认证（MFA），进而以受害者身份登录账户提币或操纵大额买卖。
  2. **后门持久化与反检测**：脚本从 `hxxps://ptpb[.]pw/OAZG` 下载经 Base64 与多层混淆的 Python `EmPyre` 后门并写入持久化配置（`com.proxy.initialize.plist`）；后门在运行前会检测本机是否开启应用防火墙 Little Snitch，若检测到则自动退出以降低暴露风险。
  3. **混名 CPU 挖矿**：同时配置 `com.apple.rig2.plist` 启动伪装为门罗币矿工名的 Mach-O 可执行文件 `xmrig2`，实际在 CPU 上运行 Yescrypt 算法为攻击者钱包 `k1GqvkK7QYEfMj3JPHieBo1m7FUkTowdq6H` 挖掘基于 Zcash 的匿名币种 Koto。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **分阶段模块化组合**：初始 Shell 脚本 `uploadminer.sh` 负责筛选 Safari `Cookies.binarycookies` 并向 `curldrop` 节点（`46.226.108[.]171:8000`）外传压缩包，随后通过管道拉取远程载荷 `OAZG` 并调用 Python 组件 `harmlesslittlecode.py`。
* **合法系统工具与开源解密复用**：`harmlesslittlecode.py` 依赖 macOS 原生 `security find-generic-password` 命令行接口触发并获取 Chrome Safe Storage 密钥，随后套用 Chromium 开源解密流程解析本地 SQLite 存储中的登录凭据与信用卡字段。
* **混淆持久化与防护避让**：`OAZG` 载荷采用 Base64 等多层编码隐藏 `EmPyre` 加密后门逻辑，并通过 `com.proxy.initialize.plist` 与 `com.apple.rig2.plist` 建立持久化；运行时主动探测 `Little Snitch` 防火墙进程并采取主动退出策略，同时借 `xmrig2` 命名掩盖 Koto/Yescrypt CPU 挖矿实质。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Mac Malware Steals Cryptocurrency Exchanges' Cookies - Palo Alto Networks Unit 42](https://unit42.paloaltonetworks.com/mac-malware-steals-cryptocurrency-exchanges-cookies)
