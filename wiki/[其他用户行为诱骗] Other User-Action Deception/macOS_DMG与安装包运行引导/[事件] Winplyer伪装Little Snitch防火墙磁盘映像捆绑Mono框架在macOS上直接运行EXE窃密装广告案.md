# [事件] Winplyer伪装Little Snitch防火墙磁盘映像捆绑Mono框架在macOS上直接运行EXE窃密装广告案

* **攻击类型**：macOS 伪装破解软件投毒与跨平台运行时规避（捆绑 Mono 框架在 macOS 上直接执行 Windows PE 载荷窃密并诱导安装广告软件）
* **活跃时间与地区**：2019 年 2 月（Trend Micro 于 2019 年 2 月 14 日披露，2019 年 6 月 26 日更正技术细节） · 全球（报告监测感染量居前的国家为英国、澳大利亚、亚美尼亚、卢森堡、南非与美国）
* **涉事软件与样本**：伪装破解压缩包名涵盖 `Little_Snitch_583_MAC_OS_X.zip`、`Paragon_NTFS_for_Mac_OS_Sierra_Fully_Activated.zip`、`Wondershare_Filmora_924_Patched_Mac_OSX_X.zip`、`LennarDigital_Sylenth1_VSTi_AU_v3_203_MAC_OSX.zip`、`Traktor_Pro_2` 等；恶意家族为 `TrojanSpy.MacOS.Winplyer.A`（`setup.dmg`）与 `TrojanSpy.Win32.Winplyer.A`（`Installer.exe`），二阶段投放 `Adware.MacOS.MacSearch` 与 `Adware.MacOS.GENIEO`；C2 地址 `54[.]164[.]144[.]252:10000` 及广告分发域 `osxappdownload[.]com`、`macapproduct[.]com`、`reiteration-a[.]akamaihd[.]net`（完整 6 组样本 SHA-256 见文末原报告）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：BT 种子站投放伪装热门 Mac 破解软件的 ZIP 与 DMG 包

* **行为序列与强迫交互**：
  1. 攻击者在多个 Torrent 种子站批量上传伪装为 Little Snitch、Paragon NTFS、Wondershare Filmora、Sylenth1、Traktor Pro 2 等商业 Mac 软件破解激活版的 ZIP 压缩包。
  2. 压缩包内包含 macOS 磁盘映像（`.dmg`），打开后呈现仿冒正版软件外观的伪装安装器（2019 年 6 月更新确认该安装器系完全伪造，并非在正版安装器中夹带）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：用户双击伪装安装器触发内置 Mono 框架在 macOS 运行 EXE

* **行为序列与强迫交互**：
  1. 受害者挂载 DMG 映像并双击伪装安装器后，应用包内的外层 Mach-O 主可执行文件 `Contents/MacOS/Installer` 启动运行。
  2. 主程序依托随包附带的 `Contents/MonoBundle/` 完整 Mono 跨平台运行时与 `.NET` 依赖库，直接在 macOS 系统上加载并执行原本属于 Windows 格式的恶意程序 `Installer.exe`。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

![阶段 2 实景（报告原图）：伪装 Little Snitch 安装器包内结构，Contents/MonoBundle 目录携带恶意 Windows 载荷 Installer.exe 与 Mono 运行时库](../../assets/report_screenshots/p1_perm/www-trendmicro-com-b7cfe63657_3089cf01.png)

#### 阶段 3：搜集 Mac 硬件指纹与第三方应用清单回传 C2

* **行为序列与强迫交互**：
  1. 恶意载荷 `Installer.exe` 采集宿主机硬件与固件画像，包括设备型号与标识、处理器规格与核心数、内存容量、Boot ROM 及 SMC 版本、硬件序列号与 UUID。
  2. 同步遍历 `/Applications` 目录收集用户安装的第三方软件列表（自动排除 Safari、Mail、FaceTime 等数十款 macOS 原生基础应用），并将汇总结果回传至远端 C2 服务器。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：自动拉取挂载多款伪装广告软件 DMG 并弹窗诱装

* **行为序列与强迫交互**：
  1. 恶意程序从远端分发地址下载多款后续安装包（如伪装 `FlashPlayer.dmg`、`macsearch.dmg` 与 `mcwnet`）并落地至 `~/Library/X2441139MAC/Temp/` 临时目录。
  2. 下载就绪后自动挂载并运行这些广告软件 DMG，在伪装成热门应用的安装向导中展示诱导文案，引导植入 `MacSearch` 与 `Genieo` 等广告劫持软件。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 后续自动挂载的广告软件安装器会伪装为热门常用软件（如 Flash Player），并在安装向导界面提示将为用户配置附加潜在不受欢迎应用（PUA）。

---

### 真实样本静态逆向与代码对抗特征

* **内置 MonoBundle 跨架构规避封装**：macOS 原生不支持直接执行 PE 格式 `.exe` 文件，Winplyer 将 `Xamarin.Mac.dll`、`libMonoPosixHelper.dylib` 及核心 `.NET` 类库完整打包进 `.app/Contents/MonoBundle/`，通过 Mono 将 Windows DLL 接口映射至 macOS 原生库，使攻击者绕开 Objective-C 开发门槛并借助非常规文件格式增加传统检测盲区。
* **平台定向特征与官方订正**：尽管核心载荷为 `.exe`，但该样本专为 macOS 运行环境构建，若直接在 Windows 主机上执行会报错退出；Trend Micro 另于 2019 年 6 月经 Apple Product Security 团队与 Objective Development 核实后更正，该恶意程序并不具备绕过 macOS Gatekeeper 的能力。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [MacでEXEファイルを実行する攻撃Winplyerを確認：Little Snitch偽装DMGとMono悪用](https://www.trendmicro.com/ja_jp/research/19/b/new-attack-confirmed-to-execute-EXE-files-on-Macs-Steals-device-information-and-downloads-adware.html)
