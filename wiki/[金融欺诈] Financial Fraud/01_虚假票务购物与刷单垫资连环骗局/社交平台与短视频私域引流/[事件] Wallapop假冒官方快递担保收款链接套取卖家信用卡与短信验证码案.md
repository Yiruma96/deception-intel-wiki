# [事件] Wallapop假冒官方快递担保收款链接套取卖家信用卡与短信验证码案

* **攻击类型**：二手交易平台仿冒官方担保收款钓鱼（Marketplace Escrow Phishing）——假买家在平台内伪造官方交易成交通知并规避敏感词风控，诱导卖家脱离平台进入 WhatsApp 与高仿快递担保收款页，套取卖家银行卡全套信息（卡号、有效期、CVV）及 3DS 一次性短信验证码实施盗刷。
* **活跃时间与地区**：2024 年 11 月至 12 月（Wallapop 官方指南披露的涉诈聊天样例订单日期为 `15.11.2024`，截图采集时间为 `2024-12-11`；西班牙国家网络安全研究所 INCIBE 同步发布预警）· 西班牙（波及 Wallapop、Vinted 等二手买卖平台）· 原文未披露具体发案总量与累计涉案金额。
* **涉事软件与样本**：
  * **被仿冒平台与服务**：Wallapop、`Wallapop Envíos`（官方快递担保交易服务）、Vinted。
  * **涉诈通信渠道与账号特征**：Wallapop 站内私信（常见注册不满 3 天、无评价、无买卖历史记录的新账号）、WhatsApp 仿冒官方客服账号（披露示例号码 `+44 7399 659157`，署名 `Equipo de Wallapop`）。
  * **披露仿冒钓鱼域名与链接**：`https://spain-wallapop.com/6yT8x`、`https://wallapop.paysecure.link/7736600134029`。
  * **官方指南披露涉诈伪造订单详情**：商品 `Botas de snowboard`（标价 `100 €`）、伪造订单号 `148390`、购买日期 `15.11.2024`、伪造买家 `Maria P`、收货地址 `30 6º D, C.P. 50018 Zaragoza, España`。
  * **样本哈希**：无已挂载本地二进制样本。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：假买家抢拍搭讪与站内规避风控套取联系方式（接触与引流）

* **行为序列与强迫交互**：
  1. 受害卖家在 Wallapop 刚发布闲置商品广告（如标价 `100 €` 的滑雪靴 `Botas de snowboard`）后，假买家立即在站内私信中表示有强烈购买意愿，常自称居住较远或希望使用官方快递担保（或诱导在平台外完成付款与发货）。
  2. 为绕过 Wallapop 聊天界面内置的安全检测气泡（系统自动提示用户切勿分享邮箱、手机号及外部支付信息），假买家直接在普通白底黑字对话框中发送带有绿色/彩带/锁头等表情符号的伪造“成交通知”，谎称“由于是首次出售，资金因安全原因被暂时扣留”或已生成订单编号，要求卖家把电子邮箱（特意要求省略 `@` 符号以规避平台拦截，如输入 `ejemplo gmail com`）或手机号码发到聊天里，以便转移至站外实施后续诱导。
* **真实诱骗原话 / 界面文案**：

> **【站内私信伪造官方通知（诱导无 `@` 发送邮箱绕过风控）】**
> * `"¡Venta realizada con éxito! Dado que esta es su primera venta, los fondos han sido retenidos por motivos de seguridad. Por favor, envíe su dirección de e/mail en este chat, pero sin incluir el símbolo @, por ejemplo: «ejemplo gmail com». ¡Le enviaremos las instrucciones necesarias!"`（“交易成功！由于这是您的首次出售，出于安全原因资金已被暂时扣留。请在本聊天中发送您的电子邮箱地址，但不要包含 @ 符号，例如：‘ejemplo gmail com’。我们将向您发送必要指引！”）
>
> **【站内私信伪造订单详情通知（套取手机号）】**
> * `"Felicidades! Su producto ha sido comprado🎉 Número de pedido: 148390 Fecha de compra: 15.11.2024 Comprador: Maria P Envío a: 30 6º D, C.P. 50018 Zaragoza, España ¿Qué debo hacer ahora? Tienes que enviar tu número de teléfono en este chat. Recibirás un SMS de Wallapop."`（“恭喜！您的商品已被购买！订单号：148390；购买日期：15.11.2024；买家：Maria P；寄送至：30 6º D, C.P. 50018 Zaragoza, España。我现在该做什么？您必须在此聊天中发送您的手机号码。您将收到一条来自 Wallapop 的短信。”）

#### 阶段 2：发送高仿快递担保收款链接并切换至 WhatsApp 假客服（诱导进入与跳转）

* **行为序列与强迫交互**：
  1. 若未套取到手机号，攻击者会直接在 Wallapop 站内聊天中发送带有官方品牌字样的外部钓鱼域名（如 `https://spain-wallapop.com/6yT8x`），谎称平台“更新了销售条款以提升安全性”，必须点击链接并按网页聊天窗口内“操作员”的指令操作，货款才会打入 Wallapop 账户余额。
  2. 一旦卖家在阶段 1 提供了手机号，攻击者即切换至 WhatsApp，使用境外号码（如 `+44 7399 659157`）冒充“Wallapop 团队（Equipo de Wallapop）”主动发送消息，推送仿冒担保收款链接 `https://wallapop.paysecure.link/7736600134029`，谎称买家已付款，只要打开链接并“申请收款”即可确认售出，随后还会有代理联系预约快递取件及“技术支持操作员”自动接入答疑。
* **真实诱骗原话 / 界面文案**：

> **【站内私信推送仿冒收款链接】**
> * `"¡Enhorabuena, has vendido tu producto! Para recibir el pago, sigue el enlace: https://spain-wallapop.com/6yT8x ¡Hemos actualizado nuestras condiciones de venta para que Wallapop sea más seguro! Sigue las instrucciones del operador en el chat: tu pago se abonará en tu saldo de Wallapop."`（“恭喜，您已售出商品！要接收付款，请访问链接：https://spain-wallapop.com/6yT8x 我们已更新销售条款以使 Wallapop 更安全！请按照聊天中操作员的指示操作：您的款项将计入您的 Wallapop 余额。”）
>
> **【WhatsApp 假冒官方团队诱骗消息（`+44 7399 659157`）】**
> * `"Buenas tardes! Gracias por utilizar nuestro servicio. Su cliente ha pagado su pedido. — https://wallapop.paysecure.link/7736600134029 — Siguiendo el enlace podras cobrar el dinero que te ha pagado el comprador, confirmando la venta de tu articulo. Una vez que hayamos recibido su dinero, nuestro agente se pondrá en contacto con usted para acordar una fecha y hora de entrega. Si tienes alguna pregunta, no dudes en hacerla en el chat. el operador de soporte técnico se unirá a usted automáticamente. Gracias, Equipo de Wallapop"`（“下午好！感谢使用我们的服务。您的客户已支付订单。—— https://wallapop.paysecure.link/7736600134029 —— 访问该链接即可收取买家向您支付的款项并确认商品售出。一旦我们收到款项，我们的代理将与您联系以约定交货日期和时间。如有任何问题请随时在聊天中提出，技术支持操作员将自动加入为您服务。谢谢，Wallapop 团队”）
> * `"Siga este enlace y solicite dinero"`（“请点击此链接并申请收款”）

![阶段 2 实景（报告原图）：Wallapop 站内伪造官方通知索要邮箱/手机号/外链与 WhatsApp +44 号码发送仿冒收款链接四联对比示例](../../../assets/report_screenshots/p3_ff/ayuda-wallapop-com-528872145f_14b46fb8.png)

#### 阶段 3：高仿快递担保收款页诱骗录入银行卡全套凭据（凭据输入）

* **行为序列与强迫交互**：
  1. 受害卖家点击站内或 WhatsApp 中的钓鱼链接，跳转至脱离 Wallapop 官方 App 与域名的高仿收款网页。
  2. 尽管卖家在交易中本应是“收款方”，钓鱼页面仍以“接收所谓买家支付的货款、向卖家银行卡转账”为借口，弹出银行卡录入表单，诱导受害人依次填写银行卡号、卡片有效期以及背面 CVV 安全码。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术（INCIBE 通报仿冒收款页诱导内容）】**
> * 在该仿冒链接页面中，页面明确向受害人指示，必须输入其本人银行卡信息，才能将所谓买家支付的钱款转账给卖家（`"En dicho enlace, se le indica a la víctima que deberá introducir los datos de su tarjeta para poder realizarle una transferencia del dinero del supuesto comprador."`）。

#### 阶段 4：索要银行 3DS 一次性短信验证码完成盗刷授权（窃密与盗刷）

* **行为序列与强迫交互**：
  1. 攻击者后台实时获取受害人在高仿页面录入的银行卡号、有效期与 CVV 后，立即向银行/商户发起一笔真实消费或扣款请求，从而触发发卡行向受害人手机发送 3DS 一次性短信验证码。
  2. 仿冒收款页面或在线假“技术支持操作员”随即弹出短信校验框，诱导卖家输入刚刚收到的银行短信验证码以“确认收款入账”，受害人提交验证码后即完成盗刷扣款授权，账户资金被直接转走。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 仿冒页面提示卖家填写收到的银行一次性短信验证码以完成“收款确认”，实则将短信验证码用于通过发卡行的 3DS 消费扣款验证。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Detectado nuevo método de fraude en tiendas de compraventa como Wallapop y Vinted - INCIBE](https://www.incibe.es/ciudadania/avisos/detectado-nuevo-metodo-de-fraude-en-tiendas-de-compraventa-como-wallapop-y)
  * [Cómo puedo identificar un comportamiento sospechoso o estafa - Wallapop](https://ayuda.wallapop.com/hc/es-es/articles/360005310418--C%C3%B3mo-puedo-identificar-un-comportamiento-sospechoso-o-estafa)
