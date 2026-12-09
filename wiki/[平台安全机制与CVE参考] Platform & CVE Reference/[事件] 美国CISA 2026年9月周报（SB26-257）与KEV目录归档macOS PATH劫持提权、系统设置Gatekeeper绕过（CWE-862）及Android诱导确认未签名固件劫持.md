# [事件] 美国CISA 2026年9月周报（SB26-257）与KEV目录归档macOS PATH劫持提权、系统设置Gatekeeper绕过（CWE-862）及Android诱导确认未签名固件劫持

* **攻击类型**：跨端权限提升与信任边界绕过 · 非受信任搜索路径劫持、授权校验缺失（CWE-862）及设备仿冒诱导单次确认刷写未签名固件
* **活跃时间与地区**：2026 年 9 月 7 日—10 月初（CISA 周报 `SB26-257` 汇总 2026 年 9 月 7 日当周披露漏洞；关联 KEV 目录检索快照收录 2026 年 9 月至 10 月初在野利用条目，全库累计 1,814 条） · 美国与全球跨平台终端（macOS、Android 及 Apple 多端设备）
* **涉事软件与样本**：
  * **macOS 生态**：`open-telemetry--opentelemetry-dotnet-contrib` 的 `OpenTelemetry.Resources.Host` NuGet 组件（`1.16.0-beta.2` 之前版本，`CVE-2026-81192`）；同周报另录 `Waves Audio Ltd.--Waves Central` for macOS（`17.0` 之前版本，`CVE-2026-86819`）；CISA KEV 目录检索入口指向 `CVE-2026-27771`（Apple / macOS 系统设置 Gatekeeper 绕过，CWE-862），同目录快照亦收录 Apple 多端产品（iOS、macOS、iPadOS）CoreGraphics 越界写漏洞
  * **Android 生态**：`Softish--EarVision` Android 配套应用及其配套 C6 耳道摄像头外设（涉及 `CVE-2026-77974`、`CVE-2026-81640`、`CVE-2026-82563`、`CVE-2026-81330`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：目标探测与信任面定位（macOS 本地与 Android 近场无线）

* **行为序列与强迫交互**：
  1. **macOS 路径解析缺陷定位（`CVE-2026-81192`）**：低权限本地攻击者识别使用受影响版本 `OpenTelemetry.Resources.Host` 的高权宿主应用；其 `host.id` 资源属性检测器在 macOS 上以相对裸名而非绝对路径调用 `sh` 与 `ioreg`，导致执行解析依赖 `PATH` 环境变量（Linux 与 Windows 不受影响）。
  2. **macOS 系统校验绕过关联（CISA KEV）**：在野攻击同步利用 macOS 信任边界与授权校验缺陷（归档索引指向 `CVE-2026-27771` / CWE-862 Gatekeeper 绕过及 Apple 多端组件在野漏洞），或借助同类高权辅助进程对 XPC 调用方未固定校验应用标识与 Team ID 的缺陷（`CVE-2026-86819`）寻找提权突破口。
  3. **Android 配套外设链路切入（`CVE-2026-81640` / `CVE-2026-82563`）**：针对 `Softish--EarVision` 配套的 C6 摄像头，邻近无线范围内的攻击者可推导出设备 Wi-Fi 密码并接入其无线网络，进而仿冒合法摄像头或置身中间人位置，篡改设备状态响应并截获应用请求（且应用允许明文传输，实时视频流经未加密 UDP 传输，`CVE-2026-81330`）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：交互诱导与执行路径劫持

* **行为序列与强迫交互**：
  1. **macOS 上下文劫持**：低权限本地攻击者通过影响 `PATH` 环境变量或向排列在系统目录之前的 `PATH` 可写目录植入恶意可执行文件，等待宿主应用触发 `host.id` 检测逻辑。
  2. **Android 端单次确认诱导（`CVE-2026-77974`）**：完成摄像头设备仿冒后，攻击者向 `EarVision` Android 应用触发固件更新流程，并在交互层面诱导用户点击一次确认操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：跨权限边界执行与未签名固件下发

* **行为序列与强迫交互**：
  1. **macOS 权限提升**：宿主应用通过 `PATH` 解析并加载攻击者控制的替代二进制，使恶意代码在宿主应用的高权限安全上下文中执行，突破本地权限隔离（该缺陷无已知临时缓解措施，仅能升级至 `1.16.0-beta.2` 修复）。
  2. **Android 未校验固件推送**：获取用户的单次确认后，`EarVision` 应用经由既无身份认证又无数字签名校验的更新通道，将攻击者指定的固件内容直接传输至目标设备。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：持久化控制与权威补丁治理基线

* **行为序列与强迫交互**：
  1. 攻击者分别在 macOS 端借高权进程上下文实现本地代码执行与持久化，或在 Android 配套生态中通过伪造外设与未签名固件刷写接管外设及通信流。
  2. 针对上述在野与高危风险，CISA 通过周报与 KEV 目录（结合 `BOD 26-04` 风险分级修补与取证分诊指令）要求受影响组织及时升级修复版本（如 `OpenTelemetry.Resources.Host 1.16.0-beta.2`、`Waves Central 17.0` 及 Apple 官方补丁），并对缺乏加密认证与签名校验的更新机制实施加固或停用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Vulnerability Summary for the Week of September 7, 2026 (SB26-257) - CISA](https://www.cisa.gov/news-events/bulletins/sb26-257)
  * [Known Exploited Vulnerabilities Catalog (macOS Gatekeeper Bypass CWE-862) - CISA](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?search_api_fulltext=CVE-2026-27771&f%5B0%5D=vendor_project%3A796&page=4)
