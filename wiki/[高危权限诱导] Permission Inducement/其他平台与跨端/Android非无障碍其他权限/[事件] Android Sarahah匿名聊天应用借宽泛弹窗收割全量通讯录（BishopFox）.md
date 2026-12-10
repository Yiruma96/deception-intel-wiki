# [事件] Android Sarahah 匿名聊天应用借宽泛弹窗收割全量通讯录（BishopFox）

* **攻击类型**：高危权限诱导 · 非必要通讯录授权弹窗与全量联系人后台回传
* **活跃时间与地区**：2017-08-28（Bishop Fox 高级安全分析师 Zach Julian 披露） · 全球（Android、iOS 及 Web） · Google Play 仅 Android 端用户达 `10,000,000 – 50,000,000`，当时约 `54%` 用户运行 Android 5 及以下系统；以测试机 `164` 条联系人推算，仅 Android 端潜在被收集的姓名、手机号与邮箱记录可能高达**数亿条（hundreds of millions）**
* **涉事软件与样本**：涉事应用为匿名社交应用 `Sarahah`（Android / iOS / Web）；远端域名 `www.sarahah.com`；回传接口 `/api/account/phonecontacts`、`/api/account/emailcontacts`；HTTP 客户端特征 `User-Agent: okhttp/3.6.0`、`Authorization: Bearer <redacted>`；涉及权限为 Android 及 iOS 通讯录访问权限

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：借匿名社交热度诱导安装与登录

* **行为序列与强迫交互**：
  1. `Sarahah` 以发送和接收匿名消息走红并吸引千万级用户安装登录，但 Bishop Fox 审查证实 Android 与 iOS 客户端内**并不存在**依赖联系人列表的“查找好友”实际功能。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：安装期隐蔽放行与登录期宽泛弹窗诱导授权

* **行为序列与强迫交互**：
  1. **Android 5 及以下系统（约占 54% 用户）**：安装后不再出现运行时二次确认，登录后（或静置一段时间后）直接静默触发外传。
  2. **Android 6+ 及 iOS 系统**：登录应用后立即弹出通讯录访问权限请求框，未向用户充分说明数据用途即引导用户点击 `"Allow"`（Android）或 `"OK"`（iOS）。
* **真实诱骗原话 / 界面文案**：

> **【iOS 系统通讯录权限弹窗内的应用说明文案】**
> * `"contacts to show you who has an account in Sarahah."`（“访问联系人以向您展示谁拥有 Sarahah 账号。”）
>
> **【Android 6+ / iOS 权限弹窗交互确认按钮】**
> * Android 6+ 弹窗确认键：`"Allow"`（“允许”）
> * iOS 弹窗确认键：`"OK"`（“好”）

#### 阶段 3：后台向 `www.sarahah.com` 连续回传全量手机与邮箱通讯录

* **行为序列与强迫交互**：
  1. 用户授权后，客户端通过 `okhttp/3.6.0` 向 `www.sarahah.com` 连续发送两次 `POST` 请求，分别上传全量手机号码联系人与全量邮箱联系人。
  2. 开发者事后回应称该功能为未来“查找好友”预留且 `"the database doesn’t currently hold a single contact"`（当前数据库未存储任何联系人），并称将在下个版本移除上传。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段端内额外弹窗话术。

---

### 真实样本静态逆向与代码对抗特征

* **1. 手机通讯录外传请求与 JSON 载荷（`www.sarahah.com`）**：

```http
POST /api/account/phonecontacts HTTP/1.1
Authorization: Bearer <redacted>
Content-Type: application/json; charset=UTF-8
Content-Length: 7659
Host: www.sarahah.com
Connection: close
User-Agent: okhttp/3.6.0
```

```json
{"newContacts":[{"name":"<redacted>","phone":"+1<redacted>"},{"name":"<redacted>","phone":"+1<redacted>"}],"oldContacts":[]}
```

* **2. 邮箱通讯录外传请求与 JSON 载荷（`www.sarahah.com`）**：

```http
POST /api/account/emailcontacts HTTP/1.1
Authorization: Bearer <redacted>
Content-Type: application/json; charset=UTF-8
Content-Length: 547
Host: www.sarahah.com
Connection: close
User-Agent: okhttp/3.6.0
```

```json
{"newContacts":[{"email":"<redacted>","name":"<redacted>"},{"email":"<redacted>","name":"<redacted>"}],"oldContacts":[]}
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bishop Fox (2017-08-28) — Hot New 'Anonymous' Chat App Hijacks Millions of Contact Data](https://bishopfox.com/blog/chat-app-hijacks-contact-data)
