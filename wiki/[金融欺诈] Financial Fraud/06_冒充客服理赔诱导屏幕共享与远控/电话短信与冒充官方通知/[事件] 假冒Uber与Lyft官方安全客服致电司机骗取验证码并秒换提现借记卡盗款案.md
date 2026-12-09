# [事件] 假冒Uber与Lyft官方安全客服致电司机骗取验证码并秒换提现借记卡盗款案

* **攻击类型**：语音钓鱼（Vishing）与短信/网页凭证钓鱼（Smishing / Credential Phishing）组合攻击 · 虚假乘客叫车触发平台接通后冒充平台总部（HQ）员工索取登录密码、双因素验证码（2FA）及个人资料，篡改即时提现账户窃取司机收入
* **活跃时间与地区**：最早于 2016 年 9 月左右（报道称“去年 9 月”，原文首次发布于 2017 年 3 月、最后更新于 2020 年 7 月 30 日）在**美国洛杉矶（Los Angeles）**针对 Lyft Express Pay 出现，随后迅速蔓延至美国其他地区并扩展针对 Uber Instant Pay，且其频次与手法复杂度持续攀升；Uber 官方帮助中心亦持续对网约车司机及 Uber Eats 商户发布同类防钓鱼安全通告。原文未披露全案总受害人数或总涉案金额（仅在 UberPeople.net 论坛帖证中提及受骗司机 `Victorvnv` 等待平台赔付已达两周）。
* **涉事软件与样本**：
  * **被仿冒平台与目标功能**：**Uber**（司机端即时提现 **Instant Pay** 及 **Uber Eats Manager** 商户后台；官方合法登录域为 `https://auth.uber.com`、`https://login.uber.com`、`https://www.uber.com/`、`https://merchants.ubereats.com` 等，合法发件域为 `@uber.com`）与 **Lyft**（司机端即时提现 **Express Pay**）。
  * **涉诈载体与示例钓鱼域名**：虚假 Uber/Lyft 乘客端叫车账号、短信链接及高仿官网钓鱼页面（报道列举的典型仿冒域名示例为 `Uberbonusride.com`）。（注：给定权威信源未披露独立恶意安装包或样本哈希；原报道配图仅含论坛截图外链与通用封面图，本地未挂载论坛帖/假站真实截图。）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（虚假叫车下单并接通司机）

* **行为序列与强迫交互**：
  1. 攻击者使用预先注册的虚假 Lyft 或 Uber 乘客账号随机发起叫车订单，精准匹配并锁定正在接单行驶中的网约车司机。
  2. 利用网约车平台自身的合法通信链路降低司机戒心——在订单建立后，攻击者通过通话（phone call）或短信（text）主动联系接单司机（Uber 官方通告亦指出此类假冒客服常通过拜访、电话、SMS 或邮件联系司机或商户）。
  3. 司机因正在驾驶途中且来电/消息由合法打车场景触发，往往难以立即核验对方真实身份，从而在接听瞬间放松防备。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 诈骗分子冒充 Uber 或 Lyft 总部（HQ）员工或官方安全/客服人员联系接单司机，借助“刚通过合法平台接单”的语境营造官方来电假象；面对新手司机或驾驶途中来不及核验的司机，利用其担心不配合“官方人员”会被停用账号（deactivation）的心理实施施压。

#### 阶段 2：电话话术施压或短信钓鱼链接诱导

* **行为序列与强迫交互**：
  1. **直接电话/短信索密与套取 2FA 验证码变体**：假冒的 Uber/Lyft 总部人员在通话中采取多种话术脚本，或以“核实司机本人身份”为由要求司机报出刚发送至司机手机的**双因素短信验证码（2-factor code）**；或以发放**强力司机奖金（Power Driver Bonus）**、**额外收入（extra earnings）**及**特别促销/奖金（special promotion or bonus）**为诱饵，直接要求司机在电话中说出账户登录邮箱与密码、社会安全号（SSN）等个人信息。
  2. **高仿官网链接引导变体（进阶手法）**：更隐蔽的变体通过短信向司机发送伪造的登录页面链接（如报道举例的 `Uberbonusride.com`），声称司机需通过该链接登录以“获得资格（qualify）”领取特别促销或奖金。
* **真实诱骗原话 / 界面文案**：

> **【假冒平台员工通话/短信逐字话术（The Rideshare Guy 披露）】**
> * `"we need the code we just texted you to verify that you are really this driver"`（“我们需要你刚才收到的那条短信验证码，以核实你确实是该名司机本人”）
> * `"hey, you need to give me your password information in order to get your Power Driver Bonus."`（“嘿，你必须提供你的密码信息，才能领取你的 Power Driver Bonus（强力司机奖金）。”）
> * 诱饵关键词：`"qualify"`（获得资格）、`"extra earnings"`（额外收入）、`"special promotion or bonus"` / `"special bonuses"`（特别促销或奖金）
>
> **【原文转述话术】**
> * 威胁分子通过短信发送跳转至高仿 Uber 页面的链接（如 `Uberbonusride.com` 样式的仿冒域名），要求司机输入账号登录凭据以“取得（qualify）”领取虚假特别优惠或奖金的资格；若某位司机未上当，诈骗分子便迅速挂断并寻找下一名“鱼饵（fish）”。

#### 阶段 3：端内强迫交互与账号接管

* **行为序列与强迫交互**：
  1. 若受害司机在电话中口头提供了登录邮箱、密码或短信双因素验证码，或在诸如 `Uberbonusride.com` 一类的高仿登录页面输入了账号凭据，攻击者立即利用这些凭据在真平台登录并接管司机账号。
  2. 许多受害司机在配合操作后并未收到任何界面异常提示，甚至事后才意识到自己的账号控制权及收款设置已被他人修改。
* **真实诱骗原话 / 界面文案**：原文未披露高仿网页登录框的逐字界面文案。

#### 阶段 4：篡改提现借记卡与秒级盗空收入

* **行为序列与强迫交互**：
  1. 攻击者登录并接管司机的 Uber 或 Lyft 账户后，直接进入结算收款设置，将司机原有的收款/银行卡信息替换为**诈骗分子自己控制的借记卡或银行账户**。
  2. 随后利用平台的 **Instant Pay**（Uber 即时提现）或 **Express Pay**（Lyft 快速提现）功能，在**数秒内（in seconds）**将司机账户内累积的当周车费收入一次性提现转入攻击者账户，导致司机当周辛苦所得瞬间清零。
  3. 事后曝光案例显示，部分受害司机需经历漫长的平台审核与退款申诉流程（例如 UberPeople.net 论坛中司机 `Victorvnv` 反映已等待两周仍未拿回被盗款项）；为此，Uber 与 Lyft 后续不得不对 Instant Pay / Express Pay 新增或更换借记卡的操作施加 **72 小时冻结核验期（72-hour hold）** 以阻断秒级换卡盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [How to spot phishing scams | Uber Help](https://help.uber.com/merchants-and-restaurants/article/how-to-spot-phishing-scams?nodeId=5c00922e-c152-4768-88e4-18308645b369)
  * [Uber Driver Scam That Steals Your Pay In Seconds - The Rideshare Guy](https://therideshareguy.com/the-phishing-scam-that-steals-driver-pay-in-seconds)
