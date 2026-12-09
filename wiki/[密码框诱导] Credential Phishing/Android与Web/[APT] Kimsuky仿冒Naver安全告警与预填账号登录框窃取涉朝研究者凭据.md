# [APT] Kimsuky仿冒Naver安全告警与预填账号登录框窃取涉朝研究者凭据

* **攻击类型**：密码框诱导 / 仿冒门户安全告警与预填账号钓鱼（兼涉移动端金融应用仿冒侧载）
* **活跃时间与地区**：2022年11月初—2023年5月 · 韩国（定向覆盖涉朝研究者、国家政策研究机构负责人、统一部关联机构账号、媒体记者、贸易从业者及金融用户）
* **涉事软件与样本**：伪装品牌涵盖 Naver（`Naver Help` / `Naver Center`）、Kakao、韩国国家政策研究机构 Webmail 及多家韩国金融机构（Shinhan Bank、Toss、K Bank、KAMCO、KakaoBank、Pepper Savings Bank、Orange Life、NH Life、Heungkuk Fire & Marine）与仿冒 `V3 mobile plus`；恶意域利用存在漏洞的 `Gnuboard 4` CMS 及韩国免费二级域（`.n-e.kr`、`.p-e.kr`、`.r-e.kr`、`.o-r.kr`、`.kro.kr`，如 `naver.o-r[.]kr`、`conf.simpleedit.n-e[.]kr` 等，解析至新加坡 `210.16.120[.]212`、`139.99.89[.]153` 与日本 `172.104.112[.]214` 节点）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：安全告警与账号核验邮件诱饵投递

* **行为序列与强迫交互**：
  1. 攻击者（归因指向 Kimsuky）自 2022年11月起冒充 `"Naver Center"`（伪装 Naver Help 客服），向韩国涉朝研究专家、记者及普通用户持续投递账号异常告警或密码变更提示邮件。
  2. 2023年初至5月间，攻击者将同一类钓鱼基础设施从门户网站延伸至韩国国家政策研究机构内部 Webmail，并按目标清单定向轮换受害者邮箱标识。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件发件人与按钮文案】**
> * 发件人显示名：`"Naver Center"`（"Naver 中心"）
> * 邮件内核验按钮：`"Check phone number"`（"核验手机号码"）
>
> **【原文转述话术】**
> * 冒充 Naver Help 发送多类安全通知，借口包括：联系方式变更通知、生成新一次性密码、陌生位置异常登录、邮箱存储空间已满、拦截可疑访问尝试以及建议立即修改账号凭据。

#### 阶段 2：真假混杂跳转与高度拟真门户伪装

* **行为序列与强迫交互**：
  1. 受害者点击邮件中的 `"Check phone number"` 或安全核验外链后，跳转至托管在被攻陷 `Gnuboard 4` 网站或 `.o-r.kr` / `.n-e.kr` 等域名的仿冒页面。
  2. 为打消受害者逐项点击核验的疑虑，仿冒 Naver 页面右上角个人菜单中仅 `"Naver Plus Membership"` 指向攻击者伪造的会员广告页，其余真实入口（如积分、博客、咖啡屋）均直连官方正版页面。
  3. 受害者在伪造会员页点击试用按钮后再次被重定向回核心盗密页；此外 `"See All Services"` 入口亦被篡改指向 `wwwid` 前缀的恶意域名。
  4. 若用户通过移动端访问同服务器集群关联的金融仿冒域名（如冒充 K Bank、新韩银行、KakaoBank 等），页面会弹出适配手机分辨率的下载引导。
* **真实诱骗原话 / 界面文案**：

> **【伪造页面导航与诱导按钮文案】**
> * 伪造入口标签：`"Naver Plus Membership"`（"Naver Plus 会员"）
> * 伪造会员页底部按钮：`"Start Free Trial Now"`（"立即开始免费试用"）
> * 顶部服务总览入口：`"See All Services"`（"查看全部服务"）
> * 移动端仿冒金融页按钮：`"Download App"` / `"Apply"`（"下载应用" / "申请"）

#### 阶段 3：预填真实账号的密码框诱导

* **行为序列与强迫交互**：
  1. 目标进入仿冒 Naver 登录校验页、Kakao 登录页或机构内部 Webmail 登录页后，页面自动在账号栏预填目标本人的完整邮箱 ID（如包含 `@naver.com` 后缀或研究机构负责人账号）。
  2. AhnLab ASEC 监测发现攻击者会高频切换同一 URL 的预填目标（例如两日内从某媒体记者账号变更为韩国统一部下属机构主账号），借“已识别身份的便捷校验”降低受害者对密码框的戒备。
* **真实诱骗原话 / 界面文案**：

> **【高仿登录校验页标题文案】**
> * `"Reconfirm Password"`（"重新确认密码"）

#### 阶段 4：凭据回传与移动端语音钓鱼扩展

* **行为序列与强迫交互**：
  1. 受害者在预填账号的密码框输入真实密码并提交后，凭据直接回传至攻击者指定的后台服务器，用以长期窃取门户邮箱及研究机构内部邮件数据。
  2. 在同源基础设施关联的移动端金融仿冒链中，用户点击 `"Download App"` 下载安装的恶意 APK 会劫持设备外呼电话并重定向至攻击者号码，并进一步诱导安装伪装为 `"V3 mobile plus"` 的恶意应用。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [AhnLab ASEC: Web Page Disguised as a Naver Login Page](https://asec.ahnlab.com/en/47530)
  * [AhnLab ASEC: Kimsuky Group's Phishing Attacks Targetting North Korea-Related Personnel](https://asec.ahnlab.com/en/52970)
  * [AhnLab ASEC: Phishing Attacks Impersonating Famous Korean Banking Apps (Naver Help Lure)](https://asec.ahnlab.com/en/44680)
