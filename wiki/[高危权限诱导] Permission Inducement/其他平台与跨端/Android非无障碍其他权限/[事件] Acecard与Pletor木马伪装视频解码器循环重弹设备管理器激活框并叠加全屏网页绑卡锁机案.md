# [事件] Acecard与Pletor木马伪装视频解码器循环重弹设备管理器激活框并叠加全屏网页绑卡锁机案

* **攻击类型**：高危权限诱导 / 设备管理器锁屏勒索与全局 HTML 覆盖层敲诈（Device Admin Persistence + HTML Overlay Blocker/Ransomware）
* **活跃时间与地区**：2014 年 4 月 — 2016 年 4 月（KSN 报告统计周期） · 全球范围（移动勒索软件 2015–2016 年高发于德国 22.90%、加拿大 19.61%、英国 16.13%、美国 15.64%、哈萨克斯坦 14.42% 及俄语区；其中 Svpeng 97% 以上受害者位于美国，Fusob 41.5% 位于德国、14.5% 位于美国，Small 近 99% 位于俄/哈/乌三国） · 2014–2015 年受移动勒索攻击用户 35,413 人，2015–2016 年增至 136,532 人；其中 `Pletor` 在 2014–2015 年占移动勒索受害用户的 9.70%
* **涉事软件与样本**：`Pletor`（被称为首个移动勒索软件样本，据信由知名银行木马 `Acecard` 作者开发）；同报告剖析的同类移动锁屏/HTML 覆盖木马家族 `Svpeng`（`Trojan-Ransom.AndroidOS.Svpeng` 勒索分支）、`Fusob`（`Trojan-Ransom.AndroidOS.Fusob`，常伪装为 `xxxPlayer` 色情视频播放器）及 `Small`（`Trojan-Ransom.AndroidOS.Small`）；主要利用权限为 Android 设备管理器权限（Device Administrator rights）及全局窗口覆盖能力；收款方式包括 iTunes 礼品卡充值码（$100–$200）、俄境内终端手机号充值（如 `+79688343708` 转账 1,900 卢布）及 $300–$500 勒索赎金；C2/分发源注册邮箱常见 `yandex.ru` 域名

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

*(注：本档案依据 Kaspersky《KSN Report: Mobile ransomware in 2014-2016》整理。报告指出 `Pletor` 为首个移动勒索样本且据信由 `Acecard` 银行木马作者打造，并在随后的家族拆解章节中以 `Fusob`、`Small` 与 `Svpeng` 为例完整还原了此类“伪装播放器诱骗下载 → 索取设备管理器 → 采集隐私/前置拍照 → 全局 HTML 窗口锁屏敲诈”的通用端侧攻击链。)*

#### 阶段 1：色情网站与短信垃圾信息诱导下载伪装播放器 APK

* **行为序列与强迫交互**：
  1. 攻击者主要通过成人色情网站（`Fusob`、`Small`、`Svpeng` 均普遍采用该渠道）或短信垃圾链接推广恶意安装包，部分样本伪装成播放视频所需的专用多媒体播放器（例如 `Fusob` 常以 `xxxPlayer` 命名）。
  2. 在部分最新监测案例中，攻击者还会借助漏洞利用工具包（exploit kit）在用户访问恶意网页时于后台静默投递木马；另有部分 `Fusob` 分发网页在用户点击下载按钮后，还会继续跳转至另一套直接索要 $100 的网页勒索页面。
* **真实诱骗原话 / 界面文案**：

> **【恶意下载页按钮文案】**
> * `"Download App Now!"`（立即下载应用！—— `Fusob` 恶意分发网页中的诱导下载按钮文案）

#### 阶段 2：环境语言筛选与强制索取设备管理器权限防卸载

* **行为序列与强迫交互**：
  1. 安装运行后，部分家族（如 `Fusob`）先调用 `Locale.getDefault().getCountry()` 检查系统国家/语言设置，若命中白名单国家（`KZ`、`AZ`、`BG`、`GE`、`HU`、`UA`、`RU`、`AM`、`BY`）则停止执行恶意动作；否则立即进入提权与锁机流程。
  2. 木马向系统请求激活**设备管理器权限（Device Administrator rights）**以阻止用户正常卸载；其中 `Fusob` 还会弹出伪装成“设备正在更新”的提示信息，并在后台直接用自身窗口覆盖“系统设置”界面，使用户无法进入设置页面撤销管理员授权或卸载应用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 触发设备管理器授权期间，`Fusob` 会向受害者展示系统提示称“设备正在进行更新（notifying the user that the device is being updated）”，以此掩护其拦截系统设置界面并防止被移除。

#### 阶段 3：后台窃取通话/浏览记录并调用前置摄像头抓拍

* **行为序列与强迫交互**：
  1. `Svpeng` 等勒索分支在获得权限后，于后台静默采集受害者的通话记录清单（list of calls）及浏览器访问历史记录（history of visited sites），并调用设备摄像头拍摄机主照片。
  2. `Fusob` 亦将设备型号、系统版本等基础信息经 Base64 编码上传至 C2，同时将用户地理位置及附带通讯录人名的通话记录经 AES 加密后上传，并内置 `getImage()` 函数调用前置摄像头拍照，以及 `inst()` 函数用于静默安装预先下载的附加 APK。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：全屏 HTML 覆盖层锁死设备并展示隐私数据实施敲诈

* **行为序列与强迫交互**：
  1. 木马使用从 C2 接收的 HTML 文件或全屏前置窗口覆盖设备上所有其他窗口，彻底阻断用户正常操作设备（利用移动设备难以像 PC 那样拆下硬盘异机清理的特点，实现高成功率的纯锁屏勒索）。
  2. `Svpeng` 在全局 HTML 覆盖层中可调用前期采集的通话、浏览历史及摄像头照片作为威慑素材，通常索要 $500 解锁赎金。
  3. `Fusob` 在全屏窗口中弹出礼品卡输入对话框，要求受害者购买并提交价值 $100 至 $200 的预付 iTunes 礼品卡充值码以换取解锁。
  4. `Small` 家族的第一、第二分支直接弹出覆盖全屏的勒索窗口（第二分支还会同步加密存储卡文件），针对俄语用户索要 700–3,500 卢布（英语版本索要 $300）；第三分支则通过 C2 或 GCM 接收 `LOCKER` / `LOCKER_BLOCK` 等指令展示定制罚款/勒索文案，并可同时拦截短信或向俄大型银行号码发送转账短信盗刷资金。
* **真实诱骗原话 / 界面文案**：

> **【恶意 C2 下发勒索弹窗文案（Small 家族真实载荷）】**
> * `"To pay the fine, transfer no less than 1,900 rubles to the phone number: +79688343708 from any terminal to top up mobile accounts in Russia! "`（为缴纳罚款，请通过俄罗斯境内任意自助终端向手机号 `+79688343708` 充值转账不少于 1,900 卢布！）

---

### 真实样本静态逆向与代码对抗特征

* **地理围栏与反制检测**：`Fusob` 样本通过调用 `Locale.getDefault().getCountry()` 比对硬编码国家代码清单（哈萨克斯坦、阿塞拜疆、保加利亚、格鲁吉亚、匈牙利、乌克兰、俄罗斯、亚美尼亚、白俄罗斯），命中即退出恶意流程；同时阻断 HTML 锁屏页中留有俄语代码注释。
* **C2 加密回传与 HTML 动态联动**：`Fusob` 将基础设备指纹采用 Base64 编码回传，将位置与带联系人的通话记录采用 AES 加密回传；HTML 锁屏界面可反过来激活客户端内置的原生函数，包括前置摄像头拍照函数 `getImage()` 及静默安装下载 APK 的函数 `inst()`。
* **GCM 与短信双通道远控指令（`Small` 第三分支）**：
  * 设备首次启动后向 C2 上报手机号、机型、IMEI 与系统版本并注册 Google Cloud Messaging（GCM），支持通过 C2 HTTP 轮询与 GCM 推送接收 `START`、`STOP`、`RESTART`、`URL`、`MESSAGE`、`UPDATE_PATTERNS`、`UNBLOCK`、`UPDATE`、`CONTACTS`、`PAGE`、`ALLMSG`、`ALLCONTACTS`、`ONLINE`、`NEWMSG`、`LOCKER`、`LOCKER_UPDATE`、`LOCKER_BLOCK`、`LOCKER_UNBLOCK`、`CHANGE_GCM_ID` 共 19 类指令；
  * 同时拦截并解析特定短信控制码：如 `3458`（禁用设备管理器）、`Deblock`（解锁设备）、`hi`/`ask`（启停移动数据）、`privet`/`ru`（启停 Wi-Fi）以及 `393838`（更新加密后的新 C2 地址）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [KSN Report: Acecard and Pletor Mobile Banking and Ransomware Analysis](https://securelist.com/ksn-report-mobile-ransomware-in-2014-2016/75183)
