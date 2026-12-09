# [sample] 俄 FSB Turla 宏脚本 macro_modified.vbs（WMI Win32_PingStatus 隐蔽 DNS 隧道与 Outlook 插件劫持实样）

* **攻击类型**：APT 文档宏植入 · 跨办公套件兼容宏触发 WMI `Win32_PingStatus` 隐蔽 DNS 隧道敲门与 Outlook GpgOL 插件持久化劫持
* **活跃时间与地区**：2024-05-17（首次捕获/归档） · 面向使用 Microsoft Office 或 LibreOffice 的政府及科研机构目标定向投递 · 归属俄罗斯联邦安全局（FSB）关联 Turla（Secret Blizzard） · 原文未披露具体发案数量与感染规模
* **涉事软件与样本**：宏模块脚本 `macro_modified.vbs`（5,513 字节，带 `Option VBASupport 1` 声明） · 滥用宿主办公组件 Microsoft Word / LibreOffice Writer 与 Outlook 插件 `GNU.GpgOL`（`Gpg4win`） · 释放路径 `%USERPROFILE%\Gpg4win\gpgol.dll`、`%USERPROFILE%\Gpg4win\tempkeys.dat` · 隐蔽 DNS 隧道权威域 `thedarktower[.]av[.]master[.]dns-cloud[.]net` · 注册表持久化键 `HKEY_CURRENT_USER\SOFTWARE\Microsoft\Office\Outlook\Addins\GNU.GpgOL`（CLSID `{3115036B-547E-4673-8479-EE54CD001B9D}`） · 归属家族 `Turla (Secret Blizzard)` · SHA-256：`d2fad779289732d1edf932b62278eb3090eb814d624f2e0a4fbbc613495c55e8` · 本地样本总库：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Turla_(Secret_Blizzard)_d2fad7792897_d2fad779289732d1edf932b62278eb3090eb814d624f2e0a4fbbc613495c55e8.zip`、`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Turla_(Secret_Blizzard)_d2fad779289732d1.vbs`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：跨平台办公文档启用宏诱发自动执行

* **行为序列与强迫交互**：
  1. 攻击者将兼容 Microsoft Word 与开源 LibreOffice Writer 的文档宏模块（`Option VBASupport 1`）嵌入诱饵文档并投递至政府或科研机构目标。
  2. 受害者打开文档并启用宏内容后，`Sub Document_Open()` 事件自动触发脚本执行，全程不向用户弹出任何额外提示框或登录界面。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：借 WMI `Win32_PingStatus` 发起无 HTTP 隐蔽 DNS 敲门

* **行为序列与强迫交互**：
  1. 宏脚本读取当前主机名（`ComputerName`），将每个字符转换为三位十进制 ASCII 编码拼接为宿主标识字符串 `ID`。
  2. 脚本不发起任何易被企业代理审计的 HTTP/HTTPS 出站请求，而是直接通过 WMI 接口（`winmgmts://./root/cimv2`）查询 `Win32_PingStatus`，将 `ID` 拼接为目标子域名 `<ID>.thedarktower[.]av[.]master[.]dns-cloud[.]net`，借助系统底层 DNS 递归解析穿透隔离网络对外通报主机上线。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：篡改文档包结构释放伪装 `GpgOL` 组件与注册表持久化

* **行为序列与强迫交互**：
  1. 脚本在 `%USERPROFILE%\Gpg4win` 创建隐藏系统属性目录（Attributes = `18`），将当前文档复制为 `%TMP%\logo.zip` 后，从内部 `word\` XML 资源目录按进程位数（32/64 位）提取伪装为字体样式文件的载荷 `fontStyles.xml` 或 `fontSettings.xml` 并重命名为 `gpgol.dll`，同时提取 `webStyles.xml` 重命名为 `tempkeys.dat`。
  2. 确认上述文件落地后，脚本向当前用户注册表写入 COM CLSID `{3115036B-547E-4673-8479-EE54CD001B9D}` 及 `GNU.GpgOL` 插件条目，将 `LoadBehavior` 设为 `3`，伪装为加密插件 `"GpgOL - The GnuPG Outlook Plugin"` 实现随 Outlook 启动持久化。
  3. 持久化写入完成后，脚本再次通过 WMI `Win32_PingStatus` 向 `<ID>in.thedarktower[.]av[.]master[.]dns-cloud[.]net` 发送带有 `in` 前缀标识的二次 DNS 敲门信标。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **VBA/VBS 文档宏核心结构（实样 `d2fad779...vbs`，5,513 字节）**：
  * 全脚本明文可读，核心隐蔽信道查询与伪装插件注册表描述信息如下：
```text
Option VBASupport 1 / Sub Document_Open()
- WMI DNS 信标查询目标：<ID>.thedarktower[.]av[.]master[.]dns-cloud[.]net
- 持久化完成确认查询：<ID>in.thedarktower[.]av[.]master[.]dns-cloud[.]net
- 伪装 Outlook COM 插件信息：
  * FriendlyName : "GpgOL - The GnuPG Outlook Plugin"
  * Description  : "Cryptography for Outlook"
  * LoadBehavior : 3 (随宿主自动加载)
  * InprocServer32: %USERPROFILE%\Gpg4win\gpgol.dll
```
* **静态对抗与分析边界特征**：
  * **零 HTTP 流量代理绕过**：完全放弃 WinHTTP/XMLHTTP 等 Web API，改用 WMI `Win32_PingStatus` 触发操作系统底层 DNS 查询外传编码后的主机标识，可绕过仅监控浏览器或应用层 HTTP 代理的边界审计。
  * **文档 XML 伪装藏匿载荷**：从宿主文档压缩包内的 `word\fontStyles.xml`、`fontSettings.xml` 与 `webStyles.xml` 剥离并重命名出 `gpgol.dll` 与 `tempkeys.dat`，规避常规附件可执行文件检查。
  * **分析边界说明**：本次核验基于静态 `macro_modified.vbs` 源码，其动态运行时的隧道域名解析状态及外部配对文档内 `gpgol.dll` 实际载荷内容不在单包文本边界内。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇由原样本归档记录及本地实样静态核验整理，关联父级事件档案 `wiki/[APT攻击] APT Campaigns/[APT] Turla Secret Blizzard ApolloShadow 运营商中间人劫持安装伪造根证书.md`）
* **真实下载样本**：
  * 来源池：`live_malwarebazaar` · SHA-256：`d2fad779289732d1edf932b62278eb3090eb814d624f2e0a4fbbc613495c55e8`
  * 本地样本总库原始归档：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/raw_archives/Turla_(Secret_Blizzard)_d2fad7792897_d2fad779289732d1edf932b62278eb3090eb814d624f2e0a4fbbc613495c55e8.zip`
  * 本地样本总库解包实样：`样本总库_All_Samples/05_APT与其他_APT_and_Other/Windows/malicious_samples/payloads/Turla_(Secret_Blizzard)_d2fad779289732d1.vbs`
