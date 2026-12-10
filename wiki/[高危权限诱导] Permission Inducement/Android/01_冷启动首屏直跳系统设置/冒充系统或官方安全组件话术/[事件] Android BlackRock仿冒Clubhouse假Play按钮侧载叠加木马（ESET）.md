# [事件] Android BlackRock仿冒Clubhouse假Play按钮侧载叠加木马（ESET）

* **攻击类型**：热点稀缺应用仿冒钓鱼站 + 假冒 Google Play 官方下载按钮诱导侧载 / 银行木马（BlackRock）借无障碍服务与悬浮窗叠加（Overlay Attack）及短信拦截窃取多平台账密与 2FA 验证码
* **活跃时间与地区**：2021-03（ESET 恶意软件研究员 Lukas Stefanko 发现，2021-03-18 由 ESET WeLiveSecurity 公开披露；当时正版 Clubhouse 仅提供 iPhone 版本、尚未发布 Android 客户端）· 全球范围（内置针对全球 **458** 款在线金融、加密货币交易所、电商购物及社交即时通讯应用的叠加窃密目标清单）
* **涉事软件与样本**：
  * 恶意木马家族与检出名：BlackRock（由 ThreatFabric 命名），ESET 检出名称 `Android/TrojanDropper.Agent.HLR`
  * 钓鱼仿冒站点：`http://joinclubhouse.mobi`（未启用 HTTPS 加密传输，且冒用 `.mobi` 顶级域名而非 Clubhouse 官方 `.com` 域名）
  * 仿冒目标与安装实体名称：仿冒纯语音受邀制社交应用 Clubhouse；下载并安装后的恶意安装包应用名称显示为 `"Install"`（未做 Clubhouse 名称伪装）
  * 滥用权限与核心能力：无障碍服务权限（Accessibility services，接管设备控制权与监测前台应用）、屏幕悬浮窗叠加（Overlay）、短信拦截（截取基于 SMS 的双因子认证一次性验证码）
  * 重点攻击目标应用清单（总计 458 款，报告列举典型代表 12 款）：Twitter、WhatsApp、Facebook、Amazon、Netflix、Outlook、eBay、Coinbase、Plus500、Cash App、BBVA、Lloyds Bank

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借未上线 Android 版热点搭建高仿 Clubhouse 钓鱼站并放置假商店按钮

* **行为序列与强迫交互**：
  1. 2021 年 3 月期间，受邀制语音聊天应用 Clubhouse 热度极高，但官方当时仅提供 iOS（iPhone）客户端、Android 版本尚未上线。
  2. 攻击者利用 Android 用户急于获取客户端的心理，搭建与 Clubhouse 正版官网界面高度一致的仿冒站点 `http://joinclubhouse.mobi`（连接未采用 HTTPS，且使用 `.mobi` 顶级域名区别于官网 `.com`）。
  3. 钓鱼页模仿 Clubhouse 邀请制欢迎文案，并在页面正下方放置一枚高度逼真的黑色 `"GET IT ON Google Play"` 官方商店下载徽章按钮诱导点击。
* **真实诱骗原话 / 界面文案**：
  > **【仿冒网站页面文案与假商店按钮（来自 Figure 1a 实景截图）】**
  > * `"Clubhouse"`
  > * `"Hey, we're still opening up but anyone can join with an invite from an existing user!"`（直译：「嗨，我们仍在逐步开放中，但任何人都可以通过现有用户的邀请加入！」）
  > * `"Sign up to see if you have friends on Clubhouse who can let you in. We can't wait for you to join!"`（直译：「注册看看你是否有朋友在 Clubhouse 上可以带你加入。我们迫不及待想让你加入！」）
  > * `"GET IT ON Google Play"`（伪造的 Google Play 官方下载按钮文案）

![阶段 1 实景（报告原图）：仿冒 Clubhouse 钓鱼站 joinclubhouse.mobi 界面与伪造的 GET IT ON Google Play 下载按钮](../../../../assets/report_screenshots/p1_perm/www-welivesecurity-com-c6fd1ae1cf_38869e2a.png)

#### 阶段 2：点击假 Play 徽章直接下发 APK 侧载安装

* **行为序列与强迫交互**：
  1. 正版网站在用户点击 `"Get it on Google Play"` 徽章后本应跳转至 Google Play 官方应用商店详情页，但该钓鱼站直接绕过应用商店，在本地浏览器自动触发恶意 Android 安装包（APK）下载。
  2. 受害者执行本地侧载安装后，设备上出现名为 `"Install"` 的应用图标（攻击者未将其应用名称伪装为 `"Clubhouse"`），该恶意释放器被 ESET 检测为 `Android/TrojanDropper.Agent.HLR`，实际投放 BlackRock 银行木马。
* **真实诱骗原话 / 界面文案**：
  > **【落地安装包实体名称】**
  > * `"Install"`（恶意 APK 下载并弹出安装提示时的显示名称）

#### 阶段 3：诱导开启无障碍服务接管终端控制权

* **行为序列与强迫交互**：
  1. 恶意程序在受害者设备上运行后，请求并诱导受害者为其开启 Android 无障碍服务（Accessibility services）。
  2. 获得无障碍服务授权后，攻击者可有效接管设备控制权，同时持续监控用户在前台启动的目标应用并拦截系统短信。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体弹窗话术。

#### 阶段 4：面向 458 款目标应用触发悬浮窗叠加窃密与短信 2FA 拦截

* **行为序列与强迫交互**：
  1. 只要受害者在终端上启动 BlackRock 内置目标清单中的任意一款应用（覆盖全球 458 款金融、加密货币交易所、电商与社交平台，包括 Twitter、WhatsApp、Facebook、Amazon、Netflix、Outlook、eBay、Coinbase、Plus500、Cash App、BBVA、Lloyds Bank 等），恶意程序立即感知前台窗口切换。
  2. BlackRock 随即在正版应用界面上方生成与目标服务高度一致的伪造登录覆盖层（Overlay），要求受害者输入登录凭据；受害者误以为正在正常登录对应平台，实则将账号与密码直接提交至攻击者服务器。
  3. 针对依赖短信验证码进行双因子认证（SMS-based 2FA）的账户，BlackRock 进一步利用短信拦截能力截获一次性验证码，使传统短信 2FA 失效并完成账户接管。
* **真实诱骗原话 / 界面文案**：
  > **【原文转述话术】**
  > * 当用户打开目标列表中的任意应用时，木马生成对应应用的窃密覆盖层并要求用户登录（`"create a data-stealing overlay of the application and request the user to log in"`）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET WeLiveSecurity (2021-03-18) — Beware Android Trojan (BlackRock) Posing as Clubhouse App](https://www.welivesecurity.com/2021/03/18/beware-android-trojan-posing-clubhouse-app)
