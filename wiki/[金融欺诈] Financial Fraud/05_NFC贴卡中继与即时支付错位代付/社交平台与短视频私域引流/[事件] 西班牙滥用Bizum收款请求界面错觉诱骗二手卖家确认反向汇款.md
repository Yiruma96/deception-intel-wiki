# [事件] 西班牙滥用Bizum收款请求界面错觉诱骗二手卖家确认反向汇款

* **攻击类型**：金融欺诈 · 反向支付请求界面诱导（Reverse Payment Request / *Bizum inverso*）
* **活跃时间与地区**：2021-12 首次通报 · 2025-04 持续高发 · 西班牙 · INCIBE 017 网络安全援助热线受理真实二手交易受害案例（单笔被骗定金 500 欧元，Bizum 资金一经确认不可逆转）
* **涉事软件与样本**：西班牙即时支付服务 **Bizum**（关联银行 App 交易确认与收款/付款请求流程）、线上二手交易平台（Plataformas de compraventa online）、陌生手机号与外部确认链接

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与急迫下单引流

* **行为序列与强迫交互**：
  1. 受害人在西班牙线上二手交易平台挂牌出售商品（如真实案例中的待售车辆），随后收到陌生买家通过平台消息或陌生电话号码的联系。
  2. 假买家表现出反常的高配合度：对高价商品不询问成色细节、不讨价还价，也不关心产品实际状态，直接表示愿意立即付款；为获取信任或制造高意向假象，主动提出先通过西班牙常用即时支付工具 **Bizum** 支付 500 欧元定金（*una señal de 500€*）以锁定或预订商品。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假买家在简短沟通后提出通过 *Bizum* 立即支付 500 欧元定金预订车辆（"ofreció una señal de 500€ a través de *Bizum* para reservar el vehículo"），不讲价也不询问商品具体状况。
> * 以交易时间紧迫等借口持续施压，催促卖家尽快配合完成 *Bizum* 操作（"insiste en que aceptes un *Bizum* sin revisar los detalles, alegando urgencia o alguna otra excusa para presionarte"）。

#### 阶段 2：发送反向收款请求与确认链接

* **行为序列与强迫交互**：
  1. 正常 *Bizum* 转账流程中，收款方无需任何点击确认操作即可自动入账；但攻击者并未向受害人发起付款，而是利用 *Bizum* 的“收款请求（*solicitud de dinero*）”功能，向受害人反向发起一笔同等金额（500 欧元）的扣款请求，或向其发送对应的确认链接。
  2. 假买家利用卖家缺乏 *Bizum* 反向请求机制认知以及急于收款的心态，要求受害人打开链接并在手机银行/Bizum 界面中点击确认“接收该笔转账”。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 假买家向卖家发送确认链接并声称需由对方点击确认以接收 *Bizum* 定金，反复催促立即接受而不留出核对交易方向的时间。

#### 阶段 3：端内界面错觉误导授权付款

* **行为序列与强迫交互**：
  1. 受害人未仔细核对交易提示究竟是“收入入账（*ingreso*）”还是“付款请求（*solicitud de pago*）”，在预设“正在收款 500 欧元”的心理锚定下点击假买家发来的链接并按下确认按钮。
  2. 在 *Bizum* 与银行 App 弹出的交易验证界面中，受害人将本应仔细辨别的“授权向对方付款 500 欧元”操作误认为“确认收款入账”，直接完成验证授权。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露该银行 App 确认弹窗的逐字界面文案；核心错觉源于受害人将 *Bizum* 的「付款请求授权界面（*solicitud de dinero / solicitud de pago*）」误判为「接收转账入账提示（*aceptar un ingreso*）」。

#### 阶段 4：不可逆扣款与二次加码收割

* **行为序列与强迫交互**：
  1. 一旦受害人完成确认，500 欧元资金立即从受害人绑定的银行账户反向划转至假买家账户；由于 *Bizum* 即时支付在完成后无法单方面撤回，资金瞬间完成转移。
  2. **二次追击**：在 INCIBE 披露的真实案例中，攻击者见首笔 500 欧元得手且受害人尚未起疑，随即尝试以更大金额再次发起同款 *Bizum* 反向收款请求，试图扩大战果；此次加码引发受害人警觉并核对银行账户流水，才发现账户非但未收到 500 欧元，反而向对方汇出了 500 欧元，随后向 INCIBE 017 热线求助。
* **真实诱骗原话 / 界面文案**：
  * 原文未披露二次发起大额请求时的具体文字话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Bizum inverso: esta nueva estafa puede costarte cara - INCIBE](https://incibe.es/ciudadania/blog/bizum-inverso-esta-nueva-estafa-puede-costarte-cara)
  * [Detectada nueva estrategia de estafa a través de Bizum solicitando dinero en vez de enviarlo - INCIBE](https://www.incibe.es/ciudadania/avisos/detectada-nueva-estrategia-de-estafa-traves-de-bizum-solicitando-dinero-en)
