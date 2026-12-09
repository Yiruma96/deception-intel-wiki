# [事件] The Hacker News报道ClickFix投放macOS Go窃密木马（2026-08）：假系统错误密码弹窗与六币种DRAIN渐进抽干链

* **攻击类型**：高危权限诱导（ClickFix 终端命令诱骗、假系统错误密码弹窗提权与多币种渐进抽干窃密木马）
* **活跃时间与地区**：2026 年 8 月 7 日由 The Hacker News 援引 Huntress 研究披露 · 面向全球 macOS 桌面及加密货币用户（原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：
  * **恶意组件**：首阶段 Bash 宿主探测与加载脚本 + 匹配 CPU 架构的 Go 编译 Mach-O 窃密载荷（内置面向 Bitcoin、Litecoin、Dogecoin、Monero、Ethereum 与 Ripple XRP 六种加密资产的 `DRAIN` 模块）
  * **基础设施**：载荷托管服务器与命令控制（C2）基础设施均归属受美、英、澳制裁的俄罗斯防弹主机商 Aeza Group
  * **同期关联生态（报道并列提及）**：面向 macOS 的 MacSync 与 Atomic Stealer（利用仿冒域名与服务端浏览器指纹及硬件校验过滤沙箱）、滥用 Windows `pcalua.exe` 配合 WebDAV/CDN 的 ClickFix 变体、利用动态 WebAssembly（wasm）与 SVG 隐写生成虚假验证页的 ClickFix 活动，以及假借电影《The Odyssey》与破解软件投递 Lumma Stealer / Remus 的窃密活动

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：ClickFix 网页诱骗粘贴命令至 macOS 终端

* **行为序列与强迫交互**：
  1. 受害者在 ClickFix 风格钓鱼页面被诱导复制恶意指令并手动粘贴至 macOS Terminal 运行，绕过常规浏览器下载隔离提示。
  2. 指令触发 Bash 探测与加载脚本，采集详尽主机系统配置并识别处理器架构，随即拉取与当前 CPU 架构匹配的 Go 编译 Mach-O 窃密载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段 ClickFix 网页引导框的具体逐字文案。

![阶段 1 实景（报告原图）：The Hacker News 绘制的 macOS ClickFix 终端执行、假系统密码框与六币种资产窃取攻击流示意图](../../../../assets/report_screenshots/p1_perm/thehackernews-com-0e3a028652_5143200d.png)

#### 阶段 2：假系统错误弹窗诱骗管理员密码实现提权

* **行为序列与强迫交互**：
  1. Mach-O 载荷启动后弹出仿冒 macOS 系统认证提示框，谎称出现系统异常且需修复受损文件，诱导受害者输入登录密码。
  2. 攻击者借获取的系统凭据完成权限提升，并为后续访问钥匙串及浏览器加密数据解除限制。
* **真实诱骗原话 / 界面文案**：

> **【假系统错误弹窗话术（原文引语与转述）】**
> * 弹窗谎称发生 `"unexpected system error"`（意外系统错误），要求受害者输入系统凭据以“恢复受损系统文件”（restoring damaged system files）。

#### 阶段 3：浏览器密码、iCloud 钥匙串与缓存凭据外传

* **行为序列与强迫交互**：
  1. Go 窃密载荷批量提取浏览器已保存密码、Apple iCloud Keychain 数据及本地缓存凭据。
  2. 将窃取的凭据打包外传至托管于 Aeza Group 防弹基础设施的远程控制服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 4：六币种 `DRAIN` 渐进式加密钱包抽干

* **行为序列与强迫交互**：
  1. 内置 `DRAIN` 模块检测受害者设备内是否存在 Bitcoin、Litecoin、Dogecoin、Monero、Ethereum 或 XRP 钱包余额。
  2. 与常见一次性清空不同，该木马支持独立计算各币种钱包 1% 资产价值，按比例缓慢抽离部分资金或全额转入攻击者控制地址，以延缓受害者察觉。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

---

### 真实样本静态逆向与代码对抗特征

* **跨架构自适应加载**：首阶段脚本采集宿主硬件及 CPU 架构特征，动态下发对应架构的 Go Mach-O 二进制载荷，增强跨平台兼容性并规避单一脚本签名检测。
* **按比例抽干与通信劫持设计**：Huntress 逆向分析截图显示，木马内置 `DRAIN` 开关与比例控制参数（`DRAIN_PCT`），通过币种映射及比特币地址类型识别（Taproot、SegWit、P2SH、Legacy）匹配攻击者替换地址，并挂钩硬件钱包接口（如 TrezorConnect 的跨窗口消息机制）以篡改交易目标。
* **抗查封防弹基础设施**：载荷分发节点与 C2 服务端统一部署在受多国制裁的 Aeza Group 基础设施之上，提升攻击链路存活周期。

![样本逆向实景（报告原图）：Huntress 披露的 DRAIN 抽干参数配置、多币种地址匹配与 TrezorConnect 消息钩子逆向片段](../../../../assets/report_screenshots/p1_perm/thehackernews-com-0e3a028652_811f7776.png)

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix Attacks Deliver macOS Stealer That Can Drain Crypto Wallets - The Hacker News](https://thehackernews.com/2026/08/clickfix-attacks-deliver-macos-stealer.html)
