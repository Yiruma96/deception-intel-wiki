# [事件] 假冒Google Business Profile商家主页违规停用通知诱导中小店主在克隆表单输入凭据案

* **攻击类型**：凭据钓鱼（Credential Phishing）/ 商家平台冒充（Google Business Profile）/ 违规停用恐吓、客服回呼社工与所有权转移劫持
* **活跃时间与地区**：2026 年 5 月（Bitdefender HotforSecurity 于 2026 年 5 月 14 日披露；主要面向全球依赖 Google 搜索与地图本地客流的中小型企业主；原文未披露具体总发案数与涉案总金额）
* **涉事软件与样本**：冒充对象为 Google Business Profile（商家资料）、Google Business Profile support（商家支持团队）、Google verification teams（验证团队）、`"Google partners"`（所谓“Google 官方合作伙伴”）、SEO/营销代理机构及顾客/法律代表；同一 Google 账号关联波及服务涵盖 Gmail、Google Drive、YouTube 与 Google Ads；攻击载体涉及钓鱼邮件、消息通知、假客服电话与自动语音电话（robocalls）、Google Business Profile 站内所有权/管理员请求（ownership or manager requests）、虚假差评敲诈以及高仿 Google 登录钓鱼页；原文未披露具体恶意域名或样本哈希

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（多渠道“24 小时停用/违规举报”恐吓与平台内权限请求）

* **行为序列与强迫交互**：
  1. **渠道一：虚假验证与停用威胁通知**：攻击者冒充 Google Business Profile 支持或验证团队，通过电子邮件或短信/消息向中小店主发送紧急告警，谎称其商家资料存在可疑活动、违反 Google 政策，必须在 24 小时内完成重新验证，否则将被停用、删除或从 Google 搜索结果中隐藏。
  2. **渠道二：虚假投诉与版权/差评恐吓**：部分攻击者伪装成顾客、法律代表或 Google 政策团队，声称商家遭到举报、展示照片侵犯版权或负面评价已触发平台调查，商家列表面临被下架风险，以此在店主忙碌的工作日制造恐慌与情绪压迫。
  3. **渠道三：假冒 Google 支持来电与自动语音电话（Robocalls）**：攻击者直接致电商户，冒充 Google Business Profile 客服宣称店铺已遭停用、将不会在 Google 上展示、验证已过期或急需更新信息以保持曝光，并催促店主立即采取行动或支付所谓验证/可见性费用。
  4. **渠道四：平台内所有权/管理员请求与伪装 SEO 服务**：另有攻击者直接在 Google Business Profile 后台发起所有权（ownership）或管理员（manager）权限申请（在特定情况下，若店主忽略该请求，经过等待期后系统可能授予访问权限）；或以 SEO 专家、`"Google partners"`（所谓“Google 官方合作伙伴”）身份兜售排名优化服务索取权限，甚至先批量刷虚假差评再主动联系敲诈“修复费”。
* **真实诱骗原话 / 界面文案**：

> **【虚假验证与停用威胁消息原话（Bitdefender 披露）】**
> * `"Your business profile will be suspended"`（“您的商家资料将被停用”）
> * `"Suspicious activity detected"`（“检测到可疑活动”）
> * `"Complete verification within 24 hours"`（“请在 24 小时内完成验证”）
> * `"Your listing violates Google policies"`（“您的商家信息违反了 Google 政策”）
>
> **【虚假来电与营销/投诉话术（引号原话 + 原文转述）】**
> * `"won’t appear on Google"`（“将不会在 Google 上显示”）
> * `"Google partners"`（“Google 合作伙伴”）
> * `"support"`（“支持团队”）
> * **原文转述话术**：假冒客服来电者向店主声称其商家列表已被停用（your listing is suspended）、商家将无法在 Google 展示、验证已过期（your verification expired）或资料需要紧急更新以维持可见性；伪装成顾客、法律代表或政策团队的通知则谎称有人举报了该商家（someone reported your business）、商家照片侵犯版权（your photos violate copyright）、负面评价触发了调查（negative reviews triggered an investigation）或商家列表存在被移除风险（your listing is at risk of removal），威吓若不点击链接、核验账号、支付费用或联系所谓“support”，商家资料将被删除、停用或从搜索结果隐藏。

#### 阶段 2：诱导进入克隆登录门户（手机窄屏 URL 遮蔽效应放大失误）

* **行为序列与强迫交互**：
  1. 由于小微企业高度依赖 Google 搜索与地图曝光获取来电咨询、预约与到店客流，且通常由店主亲自兼管运营而缺乏 IT 支持，面对“24 小时内停用”的恐吓往往在工作繁忙间隙仓促点击消息中的核验链接。
  2. 链接将受害者引导至高度仿冒 Google 官方样式的虚假登录门户（fake login pages / portals）。
  3. Bitdefender 报告特别指出，当店主在手机端打开此类钓鱼链接时，由于移动端屏幕宽度有限，地址栏中的仿冒域名更难被完整显示与仔细辨别，从而显著提升了诱导成功率。
* **真实诱骗原话 / 界面文案**：原文未披露克隆登录页内部额外文字话术，页面主要模仿官方 Google 登录表单外观。

#### 阶段 3：凭据与验证码套取（含远控与收费试探）

* **行为序列与强迫交互**：
  1. 在克隆的 Google 登录表单中，攻击者诱导店主输入其 Google 账号登录凭据（密码）与两步验证码（verification codes），以完成所谓“账号核验”或“解除停用”。
  2. 在假冒 Google 客服来电及“SEO 合作”变体中，攻击者除口头索要密码与验证码外，还可能要求店主授予电脑远程访问权限（remote access），或施压要求直接支付与搜索可见性、资料验证相关的费用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（Bitdefender 披露）】**
> * 仿冒登录门户及假冒 Google Business Profile 客服人员借“完成验证、避免下架”为由，索要店主的 Google 登录凭据（login credentials）、验证码（verification codes），并在部分电话诈骗场景中要求获取受害者电脑的远程访问权限（remote access）或催促立即付款。

#### 阶段 4：商家主页劫持、客户电话篡改、关联生态失陷与赎金勒索

* **行为序列与强迫交互**：
  1. 攻击者通过窃取的登录凭据或趁店主疏忽自动生效的所有权/管理员请求接管 Google Business Profile 控制权后，可立即修改商家联系电话（导致原本寻找商户的客户直接致电诈骗分子）、替换官网链接、篡改商家简介，甚至冒充店主回复评论。
  2. 攻击者还会利用被劫持的商家主页发布虚假动态、欺诈性链接或假联系方式直接诈骗顾客，或干脆修改安全设置将原店主彻底锁在账号之外并索要赎金以恢复访问权。
  3. 由于大量小微企业主使用同一 Google 账号管理 Gmail、Google Drive、YouTube 与 Google Ads，单一商家资料账号沦陷往往引发企业邮箱、网盘文件与广告账户的连锁风险；即便随后因异常活动触发平台封禁或审查，商户亦会在恢复期间暂时从 Google 搜索与地图消失，造成来电、预约、到店客流与营业收入的直接损失。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Got a message on Google Business? It could be a scam - Bitdefender](https://www.bitdefender.com/en-us/blog/hotforsecurity/google-business-profile-phishing-scams)
