# [事件] Zimperium披露俄罗斯Fantasy Hub安卓远控MaaS（2025-11）：假Play页、默认短信角色劫持与WebRTC音视频监控链

* **攻击类型**：高危权限诱导（俄语订阅制 MaaS 远控木马 + 仿冒 Google Play 钓鱼页 + 默认短信角色劫持 + 银行假窗口窃密 + WebRTC 音视频监控）
* **活跃时间与地区**：2025 年 11 月披露（2025-11-06，Zimperium zLabs） · 俄罗斯及俄语区（重点针对 Alfa、PSB、Tbank、Sber 等俄罗斯主流银行客户及企业 BYOD 移动终端；原文未披露具体感染规模与涉案金额）
* **涉事软件与样本**：恶意家族 `Fantasy Hub`（俄语 Android RAT MaaS，卖家称受害者为 `"mammoths"`）；伪装载体含仿冒 Google Play 钓鱼页与定制假应用（如 `Wildberries.apk` 对应钓鱼域名 `wildberries.play-market-com.online`、`TELEGRAM UNLOCK`、仿冒 Google Play 更新及假银行图标）；原生释包组件 `metamask_loader`（加载加密资产 `metadata.dat`）；高危权限以默认短信处理角色（Default SMS Handler Role）为核心，并覆盖通知管理、摄像头、麦克风与相册文件访问；原文称完整 IOC 另列于其独立仓库，正文未直接披露哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：俄语 MaaS 地下营销与 Telegram 机器人一键生成钓鱼页

* **行为序列与强迫交互**：
  1. 俄罗斯运营方通过地下渠道以订阅制 MaaS 形式推销 `Fantasy Hub`，宣称放弃易引发戒心的无障碍等复杂权限弹窗，转而依靠心理学话术与标准系统授权流程，并配套操作视频与自动化 Telegram 机器人提供 Dropper 捆绑和告警分流配置。
  2. 租户在机器人引导下选择伪装目标、上传打包 APK（如 `Wildberries.apk`），即可自动生成高仿 Google Play 钓鱼页（如 `https://wildberries.play-market-com.online`，有效期 3 天）或附带伪造好评的假冒 Telegram 下载页。
* **真实诱骗原话 / 界面文案**：

> **【地下 MaaS 招租广告原话（图 1）】**
> * `"Tired of the fact that 'mammoth' does not give access to special features? Tired of fighting Google Play and complex permissions that scare away even the most trustful users?"`（“厌倦了受害者不肯授予特殊功能权限？厌倦了与 Google Play 及吓跑最轻信用户的复杂权限作斗争？”）
> * `"Our solution works on pure psychology and standard Android resolutions, which the user gives out without thinking. ... No 'special feature' requests, no 10-second timers."`（“我们的方案依靠纯粹心理学与标准 Android 权限，用户会不假思索地授予……无需‘特殊功能’请求，也没有 10 秒倒计时。”）
>
> **【Telegram 钓鱼页生成机器人文案（图 2）】**
> * `"Шаг 6: Загрузите APK-файл приложения."`（“第 6 步：上传应用的 APK 文件。”）
> * `"✅ Страница готова, доступна 3 дня."`（“✅ 页面已就绪，有效期 3 天。”）
> * `"Приложения в Google Play – Wildberries"`（“Google Play 应用 – Wildberries”）

![阶段 1 实景（报告原图）：Fantasy Hub 俄语 MaaS 宣传页，主打绕开无障碍弹窗并聚焦默认短信权限接管与银行业务钓鱼](../../../../assets/report_screenshots/p1_perm/zimperium-com-85a61166a8_7900c0cc.png)

![阶段 1 实景（报告原图）：Telegram 机器人引导攻击者上传 Wildberries.apk 并自动生成仿冒 Google Play 钓鱼链接](../../../../assets/report_screenshots/p1_perm/zimperium-com-85a61166a8_e1966bf6.png)

#### 阶段 2：仿冒 Google Play 商店诱导下载与伪装更新侧载

* **行为序列与强迫交互**：
  1. 受害者访问高仿 Google Play 页面（如仿冒 `TELEGRAM UNLOCK` 且伪造 4.5 星评分、27 万条评论与 1000 万+下载量），点击绿色安装按钮下载恶意 APK。
  2. 安装后 Dropper 进一步伪装为“Google Play 更新”以降低疑虑，并在运行时由原生库解密释放核心载荷，同时探测运行环境与 Root 状态以规避分析。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Google Play 下载页文案（图 3）】**
> * `"TELEGRAM UNLOCK"` / `"4,5★ · 270 тыс. отзывов · 10 млн+ (количество скачиваний)"`（4.5 星 · 27 万条评论 · 1000 万+下载量）
> * `"Установить"`（安装） / `"Это приложение можно скачать на некоторые из ваших устройств."`（此应用可下载至您的部分设备。）

![阶段 2 实景（报告原图）：仿冒 Google Play 的“TELEGRAM UNLOCK”钓鱼页面，伪造评分、评论及下载量诱导侧载](../../../../assets/report_screenshots/p1_perm/zimperium-com-85a61166a8_88aaa485.png)

#### 阶段 3：单步诱导接管默认短信角色以整合高危权限

* **行为序列与强迫交互**：
  1. 伪装的“Google Play 更新”界面引导受害者将恶意应用设为系统默认短信应用（Default SMS Handler Role），避开逐一弹窗索权引发的警觉。
  2. 借助默认短信角色单一授权入口，木马同步获得短信全量读写拦截及通讯录、摄像头、文件等关联敏感访问能力，并配合通知监听权限隐蔽压制系统告警。
* **真实诱骗原话 / 界面文案**：原文提及 Dropper 以“Google Play Update（Google Play 更新）”界面过渡至默认短信授权提示，未披露逐字对白。

#### 阶段 4：仿冒俄语银行窗口窃密与 WebRTC 实时音视频监控

* **行为序列与强迫交互**：
  1. 木马借 `activity-alias` 在桌面伪造多款目标银行图标（重点瞄准 Alfa、PSB、Tbank、Sber 及自定义模板），点击后打开内嵌 JavaScript 桥接的 WebView 假登录窗口窃取账号、PIN、密码与银行卡信息。
  2. 后台持续截获、隐藏、回复或删除 2FA 短信与推送通知，批量外传短信、通话记录、通讯录及相册音视频，并可静默拨号或发起 USSD 服务代码请求。
  3. 按需从 C2 下载组件建立 WebRTC 静默实时连接，远控开启前后摄像头与麦克风直播监听（运行期间仅显示极小保活提示），同时支持远程偷拍、设备姿态监测及远程自毁清理。
* **真实诱骗原话 / 界面文案**：

> **【WebRTC 后台监听保活提示文案（原文摘引）】**
> * `"Live stream active"`（“实时流运行中”——木马在后台开启 WebRTC 音视频窃听时为维持系统存活显示的极小提示）

---

### 真实样本静态逆向与代码对抗特征

* **原生层隐蔽释放与反分析**：借助 `metamask_loader` 原生库在运行时从资产目录读取加密文件 `metadata.dat`，经定制异或与 Gzip 解压后落地执行，并引入安装环境与 Root 检测以削弱静态及动态分析效果。
* **多图标仿冒与 WebView 钓鱼桥接**：通过 `activity-alias` 将单个 APK 伪装为多款银行客户端入口，触发后以宽松配置的 WebView 渲染可定制标题与图标的假登录页，并通过 JavaScript 桥接向 C2 回传受害者输入凭据。
* **模块化远控架构与高层战术映射**：俄语控制面板统一展示设备状态、双卡信息及 Telegram 分级告警配置，整体围绕初始访问（仿冒商店钓鱼）、敏感数据收集（短信/通知/媒体窃取及 WebRTC 实时音视频监听）与命令控制（隐蔽通话/USSD、传感器状态上报及自毁开关）三大战术构建。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Fantasy Hub: Another Russian Based RAT as M-a-a-S - Zimperium](https://zimperium.com/blog/fantasy-hub-another-russian-based-rat-as-m-a-a-s)
