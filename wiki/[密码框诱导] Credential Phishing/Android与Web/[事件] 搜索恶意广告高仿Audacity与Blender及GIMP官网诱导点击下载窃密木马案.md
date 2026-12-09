# [事件] 搜索恶意广告高仿Audacity与Blender及GIMP官网诱导点击下载窃密木马案

* **攻击类型**：搜索引擎恶意广告诱骗（Malvertising） · 开源软件官网仿冒与下载诱导 · 体积膨胀免杀与信息窃密/木马投递
* **活跃时间与地区**：2022 年 10 月下旬至 2023 年 1 月（Bitdefender 于 2022 年 11 月 1 日披露 GIMP 仿冒广告案，HP Wolf Security 于 2023 年 1 月 18 日披露自 2022 年 11 月中下旬起持续约两个月的恶意广告潮） · 全球 Windows 桌面用户 · HP Wolf Security 在两个月内识别出 92 个关联 IcedID 的仿冒软件域名；伪装安装程序经空字节填充后体积达 343 MB（Audacity 样本）至 700 MB（GIMP 样本）
* **涉事软件与样本**：
  * **Vidar Stealer 行动**：仿冒开源创作软件 Audacity（`audacite[.]org`、`audacity-win-x64.exe`）、Blender（`blenderon[.]org`、`Blender3D.exe`）与 GIMP（`qiupm[.]org`、`gilimp[.]org`、`gimp-21032-setup-x64.exe`），利用 `4sync.com` 与 Dropbox 分发载荷，借 Telegram 与 Steam 社区页面隐藏控制端地址
  * **同期关联行动（IcedID / Rhadamanthys / BatLoader）**：仿冒 Notepad++、Microsoft Teams 等常用软件，借 Google Firebase 分发内含伪装 `.msi` 载荷的压缩包以投递 `IcedID`，或投递 `Rhadamanthys Stealer` 与 `BatLoader`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：搜索置顶恶意广告与近似域名引流

* **行为序列与强迫交互**：
  1. **GIMP 案例（Bitdefender，2022 年 11 月）**：用户在 Google 检索 `"GIMP"` 时，置顶恶意广告在界面上直接展示官方域名 `"GIMP.org"`，点击后却重定向至克隆官网 `gilimp[.]org`（早期亦曾借 Dropbox 分发）。
  2. **Audacity / Blender / GIMP 案例（HP Wolf Security，2022 年 11 月–2023 年 1 月）**：攻击者针对热门开源软件关键词（如 `"blender 3d"`）购买置顶搜索广告，通过仅相差个别字母的拼写仿冒域名（`audacite[.]org`、`blenderon[.]org`、`qiupm[.]org`）将用户导向一比一复刻的假官网。
* **真实诱骗原话 / 界面文案**：

> **【搜索广告展示域名伪装】**
> * 仿冒 GIMP 的 Google 广告在搜索结果中直接显示正版域名 `"GIMP.org"`，借官方域名观感诱导点击并跳转至 `gilimp[.]org`。
>
> **【原文转述话术】**
> * 仿冒页面完整复刻 Audacity、Blender 与 GIMP 正版官网的页面设计与下载按钮，外观与真实项目站点几乎无异，诱导用户点击下载所谓官方安装程序。

#### 阶段 2：克隆下载页经第三方网盘下发“增肥”安装包

* **行为序列与强迫交互**：
  1. 用户点击克隆官网上的下载按钮后，页面将其重定向至 `4sync.com`、Dropbox 或 Google Firebase 等第三方文件托管服务。
  2. 浏览器下载命名贴近正版安装包的伪装程序（如 `audacity-win-x64.exe`、`Blender3D.exe`、`gimp-21032-setup-x64.exe`）或内含伪装 `.msi` 文件的压缩包。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：利用大体积安装包降低戒心并诱导双击运行

* **行为序列与强迫交互**：
  1. 下载得到的恶意可执行文件被人为填充至 343 MB 至 700 MB，外观体积符合大型音视频或图形软件安装包预期，减少用户起疑。
  2. 受害者双击运行安装程序后，过大的文件体积使部分自动安全扫描引擎跳过检测，导致窃密木马或下载器顺利执行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：解析隐藏控制端并窃取凭据、钱包与系统资产

* **行为序列与强迫交互**：
  1. **Vidar Stealer**：运行后先访问 Telegram 或 Steam 社区等常见在线服务读取隐藏的控制端地址，拉取动态配置与凭据提取组件（`update.zip`），窃取浏览器密码、Cookie、信用卡信息、加密货币钱包、双因素认证数据、邮件与传输客户端凭据、文件列表及桌面截图后经 HTTP 外传。
  2. **IcedID 关联链路**：用户启动下载的 `.msi` 伪装安装包后，触发系统安装进程并加载改名为 `.msi` 扩展名的恶意动态库，随后回连控制端下载完整木马组件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **空字节体积填充（Binary Padding）**：攻击者在原本仅约 500 KB（Audacity 样本）至 5 MB（GIMP 样本）的窃密载荷末尾追加大量 `0x00` 字节，将其膨胀至 343 MB–700 MB，同时实现伪装大型安装包与绕过部分杀毒软件文件体积扫描上限的双重规避效果。
* **合法云存储分发与社交平台信标**：借助 `4sync.com`、Dropbox 与 Google Firebase 托管恶意安装包以混入正常企业流量；`Vidar Stealer` 进一步利用 Telegram 和 Steam 社区页面隐藏真实控制端地址，降低静态配置暴露风险。
* **非典型扩展名动态库加载**：同期 `IcedID` 恶意广告活动将恶意 DLL 伪装为常见的 `.msi` 安装包扩展名，并通过系统内置加载程序调用其导出函数以降低可疑度。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fake Software Malvertising Spreads IcedID and Infostealers - HP Wolf Security](https://threatresearch.ext.hp.com/adverts-mimicking-popular-software-leads-to-malware)
  * [Rogue GIMP Google Ad Pushed Info-Stealer Malware Through Website Replica - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/rogue-gimp-google-ad-pushed-info-stealer-malware-through-website-replica)
