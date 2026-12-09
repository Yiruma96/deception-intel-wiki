# [事件] BrazKing伪装系统安全更新诱开无障碍并实时拉取巴西网银覆盖层

* **攻击类型**：高危权限诱导（Android 未知来源侧载诱导、单步无障碍服务授权、基于无障碍窗口的实时 C2 网银覆盖层攻击与防卸载劫持）/ 移动端远程访问银行木马（RAT）
* **活跃时间与地区**：最早约 2018 年 11 月出现（早期版本曾被称为 PixStealer）；2021 年 10 月至 2022 年 2 月出现高隐蔽性升级版活跃（诱骗界面显示变更生效日期为 `16/10/2021`，IBM X-Force 于 2021 年 11 月披露、Infosec Institute 于 2022 年 2 月分析） · 主要针对巴西移动端银行用户（关联同源基础设施 Anubis Network 曾于 2020 年 12 月波及巴西、西班牙、墨西哥、英国和葡萄牙的银行机构） · 原文未披露具体感染数量或涉案金额
* **涉事软件与样本**：
  * **恶意家族**：**BrazKing**（前代版本曾被 Check Point Research 称为 **PixStealer**）
  * **伪装界面与无障碍服务名称**：假冒 Google 品牌图标与 Android 系统安全更新通知；在系统无障碍设置中将恶意服务命名为 `Atualização do Android - Clique aqui e ative a acessibilidade`
  * **高危权限与关键窗口类型**：诱导开启“允许从未知来源安装应用”（install apps from unknown sources）及 `AccessibilityService`（无障碍服务）；新版本在 `AndroidManifest.xml` 中仍保留 `SYSTEM_ALERT_WINDOW` 声明，但实际运行改用 `TYPE_ACCESSIBILITY_OVERLAY` 窗口类型配合 `WebView` 渲染 C2 实时下发的假登录页，并利用无障碍权限在无需显式申请短信/通讯录权限的情况下直接读取 SMS 与通讯录
  * **包名、C2 域名与样本哈希**：原文未披露具体 APK 包名、C2 域名或 SHA-256 哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工消息引流与假冒 Google 系统安全锁定警告

* **行为序列与强迫交互**：
  1. 攻击者通过社交工程消息向巴西目标用户投递一个 HTTPS 网页链接。
  2. 受害者打开链接后，页面冒用 Google `"G"` 标志，声称受害者的 Android 手机不符合最新安全规范、即将于指定日期起被锁定，同时给出蓝色 `"Atualizar"`（更新）按钮并标注预计仅需 1-2 分钟即可完成，制造时间紧迫感诱导点击更新系统。
* **真实诱骗原话 / 界面文案**：

> **【假冒 Google 安全更新锁定警告页（葡萄牙语原文及中文直译）】**
> * `"Seu dispositivo será bloqueado"`（您的设备将被锁定）
> * `"Seu celular não está em conformidade as novas normas de segurança para dispositivos móveis android, e será bloqueado conforme homologado pela [模糊处理]. As alterações entrarão em vigor apartir da data de 16/10/2021"`（您的手机不符合针对 Android 移动设备的新安全规范，并将依据……核准规定被锁定。相关变更将于 2021/10/16 起生效）
> * `"Tempo de conclusão estimado: 1-2 minutos"`（预计完成时间：1-2 分钟）
> * `"Atualizar"`（更新 — 诱导下载按钮文案）

#### 阶段 2：诱导开启未知来源安装与单步授权无障碍服务

* **行为序列与强迫交互**：
  1. 受害者点击 `"Atualizar"` 按钮后，移动端浏览器下载恶意 APK 文件并拉起系统包管理器进行安装；此步骤要求用户明确启用系统中“允许安装未知来源应用”（install apps from unknown sources）选项（历史同类变体亦曾试图绕过防护通过 Google Play 传播，而本轮网页引流链依赖浏览器侧载安装）。
  2. 应用安装完毕后，只需受害者完成**单一操作**——进入系统“无障碍（Accessibility）-> 已下载的服务（Downloaded services）”，点击开启带有 Google 图标、名为 `"Atualização do Android - Clique aqui e ative a acessibilidade"` 的服务，即可完全释放木马全部恶意功能。
* **真实诱骗原话 / 界面文案**：

> **【Android 无障碍设置列表伪装服务名称（葡萄牙语原文及中文直译）】**
> * `"Atualização do Android - Clique aqui e ative a acessibilidade"`（Android 更新 - 点击此处并激活无障碍功能）

![阶段 2 实景（报告原图）：左图为 BrazKing 伪装 Google 图标发出的“设备即将被锁定”强制更新诱导页面，右图为系统无障碍设置中诱导开启的“Atualização do Android”服务开关](../../../../assets/report_screenshots/p1_perm/thehackernews-com-aa6c14f17d_626a2ce3.png)

#### 阶段 3：防卸载/防重置劫持与服务端实时拉取网银覆盖层

* **行为序列与强迫交互**：
  1. 取得无障碍权限后，BrazKing 定期捕获设备屏幕内容及页面状态并实时上传至 C2 服务器；与早期版本在本地硬编码目标应用和覆盖层 URL 不同，新版将“识别当前打开了哪款银行应用”的判断逻辑完全转移至 C2 服务端执行，使攻击者无需修改 APK 即可动态调整目标银行列表。
  2. 为防止受害者发觉异常后移除木马，BrazKing 持续监控前台界面：一旦检测到用户启动杀毒软件、打开该应用的卸载界面或试图将手机恢复出厂设置（factory reset），木马便会借助无障碍模拟操作以远超人类反应的速度连续点击 `'Back'`（返回）和 `'Home'`（主屏幕）按钮，将其强行退回桌面，阻断任何卸载或重置操作。
  3. 当 C2 服务端确认目标银行 App 正在前台运行时，动态下发指令激活凭证抓取，并将对应银行的假覆盖层网页 URL 实时下发至设备端；木马在无障碍服务中利用 `TYPE_ACCESSIBILITY_OVERLAY` 窗口类型和内置 Android `WebView` 直接在合法银行应用上方渲染高仿界面（不再调用 `SYSTEM_ALERT_WINDOW` 权限），诱使受害者误以为仍在正常银行 App 内操作而继续输入敏感信息。
* **真实诱骗原话 / 界面文案**：原文未披露具体银行覆盖层内部的葡萄牙语表单文案，仅说明其由 C2 实时下发与当前前台银行高度匹配的伪造覆盖页面，诱骗受害者输入支付卡 PIN 码、登录密码与二次验证码。

#### 阶段 4：击键/短信/通讯录窃取与远控接管欺诈转账

* **行为序列与强迫交互**：
  1. 借助无障碍服务与动态覆盖层，BrazKing 全面记录用户在银行应用内的击键输入，提取账户登录密码、银行卡 PIN 码与动态二次认证（2FA）代码，并在无需显式声明读取短信和通讯录权限的情况下直接窃取设备内的 SMS 短信内容与联系人列表。
  2. 攻击者随后通过木马的远程访问控制（RAT）与输入注入（input injection）能力直接接管运行中的银行应用，获取交易授权详情并在受害者设备上发起未授权转账，将资金转移至威胁行为者控制的收款账户。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **覆盖层窗口类型演进（规避 `SYSTEM_ALERT_WINDOW` 权限审计）**：
  * IBM X-Force 分析指出，新版 BrazKing 虽然在 `AndroidManifest.xml` 中依然保留了 `SYSTEM_ALERT_WINDOW` 权限声明，但实际运行已不再使用该权限，而是将 C2 实时返回的覆盖层 URL 加载进 Android `WebView` 组件，并指定窗口类型为 `TYPE_ACCESSIBILITY_OVERLAY` 覆盖在目标银行 App 之上，从而降低引发安全告警的概率。
* **服务端驱动的目标探测与 C2 实时控制架构**：
  * 恶意软件不再内置硬编码覆盖层 URL 与静态目标银行触发器，而是周期性将屏幕内容发送给 C2；由 C2 服务端实时识别前台应用并主动下发指令激活凭证窃取与覆盖层展示。
* **隐式读取敏感数据与自保护机制**：
  * 依赖 `AccessibilityService` 即可完成读短信（SMS）、读通讯录（contacts）、击键记录（keylogger）、截屏（screen grabber）与输入注入，绕开传统敏感权限声明；并通过拦截杀毒软件、卸载页及恢复出厂设置界面的高频 `Back`/`Home` 自动点击实现持久化驻留。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [More Stealthier Version of BrazKing Android Malware Spotted in the Wild - The Hacker News (IBM X-Force)](https://thehackernews.com/2021/11/more-stealthier-version-of-brazking.html)
  * [Android malware BrazKing returns - Infosec Institute](https://www.infosecinstitute.com/resources/malware-analysis/android-malware-brazking-returns)
