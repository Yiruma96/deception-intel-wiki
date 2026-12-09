# [事件] 中文仿冒WinRAR官网下载页提供真假捆绑安装包释放多阶段木马

* **攻击类型**：高危权限诱导（仿冒装机软件官网下载与真假捆绑 SFX 静音提权投递，关联中文 Winzipper 后门木马活动）
* **活跃时间与地区**：2026 年 1 月（Malwarebytes 威胁情报团队披露） · 中文区 Windows 桌面用户（链接散布于多个中文网站）
* **涉事软件与样本**：伪装中文版官方 WinRAR 安装包（压缩包 `winrar-x64-713scp.zip`，约 `6.91 MiB`；外层 PE32 `winrar-x64-713scp.exe`；内层真安装包 `1winrar-x64-713scp1.exe` 与恶意载荷 `youhua163安装.exe`；临时目录释放加密压缩包 `C:\Users\{username}\AppData\Local\Temp\setup.hta`；内存解包字串关联 `nimasila360.exe` / Winzipper 恶意软件家族） · 仿冒分发域名：`winrar-tw[.]com`、`winrar-x64[.]com`、`winrar-zip[.]com`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：中文站点引流与仿冒 WinRAR 官方域名下载

* **行为序列与强迫交互**：
  1. 攻击者利用 WinRAR 长期被用户通过非官方渠道下载的使用习惯，在多个中文网站铺设引流链接，指向注册有近似官方名称的仿冒下载域名 `winrar-tw[.]com`、`winrar-x64[.]com` 与 `winrar-zip[.]com`。
  2. 受害者在仿冒页面下载高度逼真、采用接近官方版本号命名的压缩归档文件 `winrar-x64-713scp.zip`（`6.91 MiB`）。
* **真实诱骗原话 / 界面文案**：原文未披露仿冒中文下载网页的具体逐字界面文案，核心文件诱饵命名为高仿官方版本号的 `winrar-x64-713scp.zip` 与 `winrar-x64-713scp.exe`。

#### 阶段 2：诱导解压运行套娃式 UPX + 7-Zip SFX 自解压捆绑器

* **行为序列与强迫交互**：
  1. 受害者解压 `winrar-x64-713scp.zip` 后获得 32 位 GUI 可执行文件 `winrar-x64-713scp.exe` 并双击运行（触发 Windows 常规安装程序运行确认）。
  2. 该文件经多层套娃封装：最外层为故意制造 PE 头异常以干扰常规脱壳的 UPX 加壳层（需附加 `--force` 强制脱壳），脱壳后内层为 7-Zip 自解压包（SFX），配置了两条无等待并发执行指令 `RunProgram="nowait:\"1winrar-x64-713scp1.exe\" "` 与 `RunProgram="nowait:\"youhua163安装.exe\"..."`。
* **真实诱骗原话 / 界面文案**：

> **【真假捆绑自解压配置与诱饵文件名】**
> * 诱饵安装包名：`winrar-x64-713scp.exe` / `1winrar-x64-713scp1.exe`（真 WinRAR 官方安装程序）
> * 同捆恶意组件名：`youhua163安装.exe`（借中文「优化」「安装」字样掩护恶意属性）

![阶段 2 实景（报告原图）：Detect It Easy 对 winrar-x64-713scp.zip 静态分析显示内嵌 PE32、UPX(3.03) 与 7-Zip SFX 多层套娃结构](../../assets/report_screenshots/p1_perm/www-malwarebytes-com-941f432f8d_027cc973.png)

#### 阶段 3：前台真软件正常安装掩护与后台系统画像探活

* **行为序列与强迫交互**：
  1. 两条 `nowait` 指令同时触发后，前台立即弹出真正的官方 WinRAR 安装向导（`1winrar-x64-713scp1.exe`），受害者按正常流程完成安装后毫无察觉，极大降低怀疑。
  2. 与此同时，后台静默运行的 `youhua163安装.exe` 在 `C:\Users\{username}\AppData\Local\Temp` 释放加密的 ZIP/HTA 文件 `setup.hta` 并于运行时直接解包至内存，首先读取 Windows 用户配置文件（Windows Profiles）等敏感系统信息，以根据宿主机环境动态筛选最适配的后续木马载荷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗界面文案（前台直接展示正版 WinRAR 安装流程作为视觉掩护）。

#### 阶段 4：内存解包释放 Winzipper 关联后门实现远控与持久化

* **行为序列与强迫交互**：
  1. 动态内存转储显示 `setup.hta` 在内存中解密并关联典型仿冒安装器后门文件 `nimasila360.exe`，归属针对中文环境的 **Winzipper** 恶意软件活动。
  2. 驻留成功后在系统后台建立隐蔽持久化后门，赋予攻击者远程控制受感染主机、窃取敏感数据以及按需投放更多恶意软件的能力。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（全程后台静默驻留）。

---

### 真实样本静态逆向与代码对抗特征

* **反静态脱壳对抗**：外层 `winrar-x64-713scp.exe` 在 UPX（v3.03）压缩层中故意构造 PE 头部异常与不可读资源节（`Generic[Unreadable resources]`），导致标准 `upx -d` 因校验异常直接中止，必须使用 `upx -d --force` 才可还原内层 7-Zip SFX。
* **并发伪装执行（`nowait`）**：7-Zip SFX 配置脚本采用 `RunProgram="nowait:..."` 同时拉起正版 `1winrar-x64-713scp1.exe` 与中文命名恶意载体 `youhua163安装.exe`，借正版安装体验掩盖后台加载耗时。
* **内存直解与中文字符混淆**：载荷文件名混入中文字符「安装」增加传统 ASCII 字串分析难度，并将加密 `setup.hta` 在运行时直接解包至内存以规避磁盘静态特征扫描（内存转储检出 `nimasila360.exe`）。

---

### 来源清单（权威网页 + 真实样本归档）

* [Malwarebytes: Fake WinRAR Downloads Hide Malware Behind Real Installer](https://www.malwarebytes.com/blog/threat-intel/2026/01/fake-winrar-downloads-hide-malware-behind-a-real-installer)
