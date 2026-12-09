# [事件] XCSSET恶意软件寄生已获授权的Zoom与Skype应用捆绑包静默继承屏幕录制TCC权限截屏案

* **攻击类型**：macOS Xcode 供应链投毒、TCC（透明、同意与控制）零日权限绕过（CVE-2021-30713）与无弹窗静默截屏窃密（涉及初始访问、权限提升与防御规避核心战术）
* **活跃时间与地区**：XCSSET 家族最早于 2020 年 8 月被披露；Jamf Protect 于 2021 年监测到在野变体激增并发现该 TCC 零日利用，苹果于 macOS 11.4 修复（Jamf 于 2021 年 5 月 24 日公开披露） · 面向全球 macOS 开发者群体 · 发现多枚此前未被 VirusTotal 检出的受感染 GitHub Xcode 工程样本（原文未披露具体受害规模）
* **涉事软件与样本**：恶意家族 XCSSET（基于 AppleScript 并串联 Shell/Python 脚本的 macOS 恶意软件）；利用漏洞 `CVE-2021-30713`；核心模块 `screen_sim.applescript` 与动态生成的后台截屏子应用 `avatarde.app`（置 `LSUIElement=true` 并应用空白图标）；寄生宿主目标为已获屏幕录制授权的视频会议等常规软件（`donorApps`，原文实证路径 `/Applications/zoom.us.app/Contents/MacOS/avatarde.app`）；代表性 C2 域名包括 `trendmicronano[.]com`、`findmymacs[.]com`、`adoberelations[.]com`、`icloudserv[.]com` 等；无关联本地实样

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：GitHub Xcode 工程投毒与开发者本地触发

* **行为序列与强迫交互**：
  1. 攻击者将恶意载荷植入并借助 GitHub 公开代码仓库扩散受感染的 Xcode 开发项目，诱导 macOS 开发者克隆并下载至本地。
  2. 当开发者在本地 Xcode 中打开或构建该工程时，隐藏的恶意构建逻辑随即在后台自动执行，无需额外界面诱导。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：多脚本载荷下载与已授权宿主应用探测

* **行为序列与强迫交互**：
  1. XCSSET 通过 AppleScript 调度 Shell 与 Python 脚本从 C2 服务器拉取 `screen_sim.applescript` 截屏模块，并落盘暂存于用户缓存目录（`~/Library/Caches/GameKit`）。
  2. 恶意脚本读取内置的常见协作与工具软件标识清单（`donorApps`），调用系统 Spotlight 命令行索引检索本机已安装且通常由用户预先授予“屏幕录制（Screen Recording）”权限的合法宿主应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：寄生合法应用包体与零弹窗继承 TCC 权限

* **行为序列与强迫交互**：
  1. 定位到已授权宿主（例如视频会议软件 `zoom.us.app`）后，恶意脚本在本地将截屏载荷编译为独立 AppleScript 应用 `avatarde.app`，修改其配置启用后台隐藏模式（`LSUIElement`）并替换空白图标以隐匿视觉痕迹。
  2. 随后将该恶意子应用直接写入宿主应用内部可执行目录（如 `/Applications/zoom.us.app/Contents/MacOS/avatarde.app`），并在 macOS 11 及以上版本为其附加本地临时自签名（ad-hoc signature）。
  3. 借助 `CVE-2021-30713` 缺陷，寄生于宿主包体内的恶意子应用在运行时自动继承宿主的 TCC 隐私授权，完全绕过 macOS 系统向用户弹出“屏幕录制”同意确认框的默认保护机制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（本阶段通过零日漏洞静默继承宿主权限，刻意规避触发系统 TCC 交互弹窗）。

![阶段 3 实景（报告原图）：macOS 安全与隐私设置中的屏幕录制（Screen Recording）TCC 授权界面，已勾选的 zoom.us 等合法软件被 XCSSET 选作寄生继承权限的宿主应用](../../assets/report_screenshots/p1_perm/www-jamf-com-1629c16164_da8ca853.png)

#### 阶段 4：静默全屏截取与隐私数据外传

* **行为序列与强迫交互**：
  1. 在继承宿主 TCC 权限且无 Dock 图标与弹窗提示的情况下，`avatarde.app` 于后台持续静默截取受害者桌面屏幕画面。
  2. 结合 XCSSET 原有的 Safari Cookie 窃取等机制，采集到的桌面隐私与开发机敏感信息经由伪装知名品牌名称的 C2 域名外传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **宿主筛查与寄生构造机制**：逆向 `screen_sim.applescript` 发现，载荷围绕 `verifyCapturePermissions` 与 `createDonorApp()` 组织核心流程，先遍历筛选本地具备屏幕共享需求的高信任宿主应用，再动态编译后台小程序并嵌入宿主目录树。
* **隐匿化与签名冲突痕迹**：载荷通过配置后台运行标记与空白图标消除用户视觉感知，并针对高版本 macOS 实施本地自签名以满足运行前提；然而向已公证第三方应用包内塞入自签名嵌套应用会造成内外数字签名主体不一致，构成高置信度检测锚点。
* **影响边界与防御要点**：研究验证 `CVE-2021-30713` 并非仅限屏幕录制权限，宿主应用已获得的完全磁盘访问（Full Disk Access）等其他 TCC 权限同样可被继承；防御端除及时升级至 macOS 11.4 及以上修复版本外，应重点监测 `/Applications` 目录下嵌套子应用的异常创建及宿主与子包间的数字签名一致性校验。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Zero-Day TCC Screen Recording Bypass Discovered in XCSSET macOS Malware](https://www.jamf.com/blog/zero-day-tcc-bypass-discovered-in-xcsset-malware)
