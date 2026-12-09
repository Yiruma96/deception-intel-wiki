# [事件] 智利仿冒BancoEstado与IPS紧急补贴钓鱼网页套取网银密码

* **攻击类型**：凭据与银行密钥钓鱼（Credential Phishing / Smishing / Vishing），仿冒智利社会保障局（IPS ChileAtiende）及智利国家银行（BancoEstado）发放紧急民生补贴或账户解冻通知，诱导受害者在钓鱼网页或电话按键中交出银行账号、网银密码及 CuentaRUT 口令
* **活跃时间与地区**：2026 年 5 月（智利国家网络安全局 ANCI 于 `2026-05-08` 发布关联凭据泄露与高可信钓鱼预警，IPS ChileAtiende 专题页持续通报相关仿冒诈骗模式） · 智利全国 · 具体发案数与涉案总金额原文未披露（ANCI 公告同时提及数据在 **Rutify** 等平台被公开，但核查确认政府基础设施及 ClaveÚnica 未发生大规模入侵，部分未授权访问系历史泄露或 **infostealer** 窃取的有效凭据所致）
* **涉事软件与样本**：仿冒机构与产品为智利社会保障局 **IPS ChileAtiende**（官方域名 `ips.gob.cl` / `chileatiende.cl`）、智利国家银行 **BancoEstado** 及其国民借记卡账户 **CuentaRUT**、数字身份系统 **ClaveÚnica**（官方仅通过 `.gob.cl` 域名发信且不附链接）；涉案通道涵盖钓鱼邮件、手机短信（SMS）、WhatsApp 消息、社交平台私信（DM）与仿冒账号，以及虚假补贴申领/银行登录网页；具体钓鱼域名与样本哈希原文未披露

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（借灾情与补贴名义多渠道投递钓鱼诱饵）

* **行为序列与强迫交互**：
  1. 诈骗团伙趁森林火灾、暴雨、洪涝等气候灾害或公共卫生紧急事件、以及 **Aporte Familiar Permanente** 等民生福利发放节点，结合此前泄露或在 Rutify 等平台流通的个人数据，提高诱饵可信度与针对性。
  2. 攻击者通过手机短信（SMS，即 Smishing）、电子邮件（Phishing）、WhatsApp 或社交平台私信（DM）向智利民众批量投递通知，谎称收件人有一笔当月 IPS 款项、紧急补贴或包括“生活物资箱（caja de mercadería）”在内的未领福利等待激活或已被冻结。
  3. 在同步活跃的语音钓鱼（Vishing）变体中，假冒公职人员或银行人员直接致电受害者，声称其有一笔待领或被扣留的补贴需通过电话办理转账激活。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（IPS ChileAtiende 披露的邮件 / SMS 常见诱骗说辞）】**
> * **快速领款诱饵**：邮件或短信通知收件人，为使当月 IPS 补贴付款生效，必须点击消息中的链接并输入银行账户与密码（`"para hacer efectivo tu pago del IPS de ese mes, debes hacer clic en un vínculo donde te piden ingresar tu cuenta y clave del banco"`）。
> * **紧急补贴诱饵**：声称受害者已有一笔获批的紧急补贴待领取，但领取前必须提交银行密码等资料（`"tienes un supuesto bono de emergencia aprobado, pero para cobrarlo, debes ingresar tus datos como la clave o contraseña bancaria"`）。
> * **账号异常 / 紧急改密解锁诱饵**：仿冒机构来信，声称检测到账户存在可疑活动、账户即将被冻结，或有一笔福利处于冻结状态，要求收件人**紧急更新密码**或点击按钮验证信息以解锁领取（`"actualizar URGENTEMENTE una contraseña o que valides tu información para recibir un supuesto beneficio que estaría bloqueado"` / `"que se detectó actividad sospechosa en una cuenta... que tu cuenta será bloqueada si no cambias tu contraseña"`）。
> * **实物物资箱诱饵**：邮件告知收件人尚有多项 IPS 福利未领取，其中包含一份生活物资箱，要求点击所附链接办理（`"tienes varios beneficios del IPS sin cobrar, entre los que se cuenta una caja de mercadería"`）。
> * **语音来电诱饵（Vishing）**：来电人员冒充公职或银行人员，声称受害者有 `Aporte Familiar Permanente` 等未领或被扣留补贴可经银行存款发放，要求配合口述或按键操作（`"tienes disponible el pago de un bono que aún no has cobrado"`）。

#### 阶段 2：诱导进入高仿补贴申领与银行登录钓鱼页面

* **行为序列与强迫交互**：
  1. 受害者点击 SMS 或邮件中附带的外部钓鱼链接，进入未经授权却冒用 IPS ChileAtiende 或 BancoEstado 官方标识（Logo）与视觉样式的高仿网页。
  2. 钓鱼页面延续“福利待申领/即将过期冻结/需验证身份核对”的紧迫叙事，引导受害者进入下一环节的表单或银行凭据核验界面。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 高仿钓鱼页面盗用机构官方 Logo 等视觉标识以假乱真，要求用户通过页面按钮进入身份及账户信息确认流程以完成补贴发放或解除锁定。

#### 阶段 3：端内强迫交互与网银凭据输入 / 按键窃密

* **行为序列与强迫交互**：
  1. **网页密码框输入**：高仿网页以“确认收款银行账户”或“重新验证账户安全”为由，要求受害者在钓鱼表单中输入个人姓名、身份证号（RUN）、银行账号以及 **BancoEstado / CuentaRUT** 网银登录密码（`clave` / `contraseña bancaria`）。
  2. **电话双音多频按键（DTMF）变体**：在语音来电变体中，假冒人员要求受害者报出银行账号，并指示其直接在手机拨号键盘上按出 CuentaRUT 或网银密码，攻击者通过识别双音多频按键音（`multifrecuencia de tonos dual`）直接解析所按数字。
  3. **“小额验证存款”与 WhatsApp 劫持变体**：部分变体要求受害者先向指定账户转入一笔小额资金“以验证银行账户可正常收款”，或诱导通过 WhatsApp 转发验证码以劫持其即时通讯账号。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * **网银凭据索取**：网页或来电要求输入或报出银行账号、CuentaRUT 密码及网银口令，声称这是完成补贴入账的必要验证步骤。
> * **小额验证汇款说辞**：声称货币补贴当前处于滞留状态，需先存入一笔小额款项以核验银行账户功能正常，方可解锁补贴（`"depositar una pequeña suma de dinero para verificar que la cuenta bancaria funciona"`）。

#### 阶段 4：窃密、盗刷与关联二次渗透

* **行为序列与强迫交互**：
  1. 钓鱼站点及 DTMF 监听端实时捕获受害者的银行账号、网银密码、CuentaRUT 口令及个人身份资料（RUN 等）。
  2. 攻击者随即登录受害者网银账户盗转资金，或将窃取的账号密码与个人资料用于身份冒充及进一步实施欺诈（包括劫持 WhatsApp 后冒充受害者向通讯录亲友借钱）。
  3. 在部分企业与机构场景中，攻击者亦结合历史泄露或信息窃取木马（infostealer）获取的有效凭据，冒用工作人员账号非法提取内部敏感数据。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Más Vale Prevenir - IPS ChileAtiende](https://www.ips.gob.cl/mas-vale-prevenir)
  * [Actualización ANCI: filtraciones por robo de credenciales](https://anci.gob.cl/noticias/actualizacion-anci-filtraciones-por-robo-de-credenciales)
