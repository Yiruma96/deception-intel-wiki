# [事件] Cyble披露RedHook越南政务金融钓鱼早期版本：诱开悬浮窗与无障碍叠加skt9 WebSocket远控及中文后台溯源案

* **攻击类型**：Android 银行木马（RAT）/ 仿冒政务与金融机构网站钓鱼分发、悬浮窗与无障碍服务诱导、WebSocket 远控及覆盖层钓鱼窃密
* **活跃时间与地区**：具体日期原始简报未单列（由 Cyble Research and Intelligence Labs / CRIL 分析披露，经 The Cyber Express 与 SC Media 报道；其暂存域名与暴露数据桶关联更早期的越南欺诈行动） · 越南（针对越南移动用户）
* **涉事软件与样本**：
  * **恶意家族**：`RedHook`（新型 Android 银行木马）
  * **伪装载体**：仿冒越南金融机构与政府组织的非法网站、木马化 APK 文件（trojanized APK）
  * **远控信道与归因痕迹**：基于 `skt9` 的 WebSocket 远控（WebSocket over `skt9`）；C2 管理界面、日志字符串与内部代码均包含中文文本（指向中文威胁行为者）；暂存域名（staging domain）及一处暴露的数据存储桶（exposed data bucket）引用了更早期的越南欺诈行动
  * **核心滥用权限**：悬浮窗叠加权限（Overlay Access）、Android 无障碍服务（Android Accessibility Services）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒越南政务与金融机构网站搭建与引流

* **行为序列与强迫交互**：
  1. 威胁行为者搭建非法钓鱼网站，专门高仿越南金融机构及政府组织门户，面向越南移动用户开展钓鱼引流。
  2. CRIL 研究人员进一步追溯发现，该钓鱼行动使用的暂存域名以及一处暴露的数据存储桶均关联至更早期的越南欺诈行动基础设施。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 恶意网站直接仿冒越南金融机构与政府组织的官方门户页面，利用权威机构身份诱导越南移动用户信任并下载安装包（原文简报未披露具体页面逐字文案）。

#### 阶段 2：诱导下载并安装木马化 APK

* **行为序列与强迫交互**：
  1. 受害者在仿冒越南政府或金融机构的钓鱼页面诱导下，下载并安装携带 `RedHook` 恶意载荷的木马化 APK 文件。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：安装后立即索要悬浮窗叠加与无障碍权限

* **行为序列与强迫交互**：
  1. 木马化 APK 完成安装并启动后，立即向用户发起两项核心高危权限请求：悬浮窗叠加权限（Overlay Access）以及 Android 无障碍服务权限（Android Accessibility Services）。
  2. 两项权限分别为后续覆盖层钓鱼页面的顶层遮罩投放与全局输入/界面控制提供支撑。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：建立 `skt9` WebSocket 远控通道并实施覆盖层窃密与应用装卸

* **行为序列与强迫交互**：
  1. 获取权限后，RedHook 通过 `skt9` 上的 WebSocket 建立远控（RAT）通信通道连接中文 C2 后台。
  2. 攻击者借此动态下发并展示覆盖层钓鱼页面（overlay phishing page）、实时记录用户按键（keylogging）、外泄通讯录与短信内容，并能够远程在受害设备上执行应用的安装或卸载操作。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Novel RedHook Android Trojan Targets Vietnamese Financial & Government Users via Overlay, Accessibility & skt9 WebSocket - SC Media](https://www.scworld.com/brief/novel-redhook-android-trojan-sets-sights-on-vietnam)
