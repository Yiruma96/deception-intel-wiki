# [事件] Ghimob巴西移动银行木马伪装企业文档与应用更新诱导开启无障碍实施全屏黑屏遮罩转账案

* **攻击类型**：移动银行木马（Mobile Banking Trojan / RAT）· 跨平台投递（User-Agent 分流）+ 伪装办公/通讯软件侧载 + Android 无障碍服务滥用（防卸载自保、UI 节点树窃密、锁屏图案录制与全屏黑屏/网页遮罩后台盗转）
* **活跃时间与地区**：2020 年 9 月（C2 日志时间戳显示 `Sep 24 2020 3:23:28 PM`）至 2020 年 11 月公开披露 · 主要受害者集中于巴西（Kaspersky 遥测图显示巴西处于 52–78 名受影响用户的高发区间，其余多国为 1–27 名区间），但恶意载荷内置监测并针对全球共 **153 款**金融与支付应用（巴西 112 款、各国加密货币应用 13 款、国际支付系统 9 款、德国 5 款、葡萄牙 3 款、秘鲁 2 款、巴拉圭 2 款、安哥拉 1 款、莫桑比克 1 款）
* **涉事软件与样本**：
  * **威胁组织与家族**：`Guildma`（隶属拉美银行木马集合体 `Tétrade`）· 家族名 `Ghimob`（Kaspersky 检出名 `Trojan-Banker.AndroidOS.Ghimob`）
  * **伪装应用名与包名**：`Google Defender`、`Google Docs`、`WhatsApp Updater`；日志中观测到的包名与版本为 `com.sysdroidxx.addons - v:3.1`，无障碍服务伪装显示名称为 `Ativar Google Docs`
  * **C2 与基础设施**：未上架 Google Play，托管于 Guildma 运营者注册的多个恶意域名；采用硬编码 C2 提供商的“回退通道（fallback channels）”机制，结合 Cloudflare 防护与 DGA 隐藏真实 C2 地址，通过 HTTP/HTTPS 通信；命令 `301` 日志中披露的连接链接为 `hxxp://www.realcc.com`
  * **高危权限与能力**：Android 无障碍服务（Accessibility Mode）、防手动卸载/防重启/防关机、应用抽屉隐藏图标、锁屏手势图案录制与重放解锁、全屏黑屏或网页遮罩覆盖
  * **参考 MD5 哈希（10 个）**：`17d405af61ecc5d68b1328ba8d220e24`、`2b2752bfe7b22db70eb0e8d9ca64b415`、`3031f0424549a127c80a9ef4b2773f65`、`321432b9429ddf4edcf9040cf7acd0d8`、`3a7b89868bcf07f785e782b8f59d22f9`、`3aa0cb27d4cbada2effb525f2ee0e61e`、`3e6c5e42c0e06e6eaa03d3d890651619`、`4a7e75a8196622b340bedcfeefb34fff`、`4b3743373a10dad3c14ef107f80487c0`、`4f2cebc432ec0c4cf2f7c63357ef5a16`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：催款诱饵投递与跨平台 User-Agent 分流引流

* **行为序列与强迫交互**：
  1. Guildma 运营者沿用与 Windows 银行木马战役相同的分发基础设施，向目标用户发送以巴西葡萄牙语撰写的钓鱼电子邮件，伪装成债权人或催款方发出通知并附带恶意链接，诱导收件人点击链接查看详情。
  2. 同一恶意 URL 根据访问端浏览器的 `User-Agent` 动态分流投递载荷：若为 Windows 环境则返回压缩包（ZIP），若检测到是基于 Android 的移动端浏览器，则直接下发伪装成流行工具或更新包的 Ghimob APK 安装器。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 钓鱼邮件以债权人名义撰写（巴西葡萄牙语），声称提供供收件人查看更多详情的链接，诱使受害者点击下载伪装成 `Google Defender`、`Google Docs` 或 `WhatsApp Updater` 的安装程序。

![阶段 1 实景（报告原图）：Ghimob 全球受影响用户分布遥测图，巴西处于 52–78 名受影响用户的红色高发区间](../../../../assets/report_screenshots/p1_perm/securelist-com-79f13e3744_3034e283.png)

#### 阶段 2：侧载安装与环境规避自检

* **行为序列与强迫交互**：
  1. 受害者从攻击者注册的外部恶意域名下载并侧载安装伪装为 `Google Defender`、`Google Docs` 或 `WhatsApp Updater` 的 APK（如 `com.sysdroidxx.addons`）。
  2. 恶意应用首次启动时立即执行反分析检查：探测常见模拟器特征（较新版本将模拟器名称清单迁移至加密配置文件中）、检查进程是否附加调试器，以及检测清单文件中的 `debuggable` 标志；一旦命中任一调试或模拟器条件，木马直接自行终止运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：端内强迫交互诱导开启无障碍服务并隐藏防卸载

* **行为序列与强迫交互**：
  1. 通过反分析检查后，Ghimob 立即向用户弹出默认的 Android 无障碍设置窗口（Accessibility window），利用伪装的办公或系统组件名称（如 `"Ativar Google Docs"`）诱导受害者手动授予无障碍服务权限。
  2. 成功获取无障碍权限并完成感染后，木马从应用抽屉中隐藏自身图标，并将设备型号、是否启用锁屏密码及机内已安装的目标金融应用名称与版本号上报至通知服务器。
  3. 借助无障碍权限建立强驻留与防清除机制：一旦用户尝试进入系统设置手动卸载 Ghimob、重启或关闭设备，木马即通过无障碍事件拦截并阻断操作，强行退回或屏蔽卸载路径。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务名称伪装文案】**
> * `"Ativar Google Docs"`（启用 Google Docs）

#### 阶段 4：UI 节点树窃密、锁屏图案录制与全屏黑屏遮罩后台盗转

* **行为序列与强迫交互**：
  1. 木马解密配置中的硬编码 C2 提供商列表，通过带有样本特定目录参数的请求逐一联系“回退通道（fallback channels）”以获取受 Cloudflare 防护与 DGA 隐藏的真实 C2 地址。
  2. 不同于 BRATA 使用 `MediaProjection` API 实时录屏或叠加 WebView 假页面的做法，Ghimob 针对低带宽环境优化，通过无障碍服务直接抓取当前活动窗口的控件节点文本与描述（C2 命令 `"301"` 返回 `LOG GERAL` 视图树及 `SALDOS` 余额信息），重点监控 `saldo`（余额）、`investimento`（投资）、`empréstimo`（贷款）、`extrato`（对账单）等葡萄牙语金融关键词及 6 位/8 位银行密码（`Senha de 8 digitos`、`Senha de 6 digitos`）。
  3. 即便设备设有锁屏图案，Ghimob 也能录制受害者的解锁手势并在后续远程重放解锁手机。
  4. 当攻击者准备执行欺诈转账时，在受害者屏幕上投射全屏黑色遮罩或全屏打开某个网页作为掩护；在受害者注视遮罩画面的同时，攻击者在后台直接操控受害者手机上已打开或已登录的真实银行、金融科技、支付或加密货币应用完成盗转，从而规避金融机构的设备指纹识别与反欺诈行为风控。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **反调试与配置加密特征**：启动阶段检测常见模拟器、附加调试器及 manifest `debuggable` 标志，新版将模拟器特征列表移入加密配置文件；真实 C2 地址通过 DGA 与多级硬编码回退通道动态拉取。
* **C2 命令 `"301"` 节点树回传结构与监控字段**：以下为报告披露的 Ghimob 样本（包名 `com.sysdroidxx.addons - v:3.1`，伪装无障碍服务 `Ativar Google Docs`）通过无障碍提取活动窗口结构与账户余额的真实回传日志片段：

```text
Client:[TARGETED APP]
ID: xDROID_smg930a7.1.125_7206eee5b3775586310270_3.1
Data:Sep 24 2020 3:23:28 PM
Ref:unknown SAMSUNG-SM-G930A 7.1.1 25
KeySec:trueKeyLock:falseDevSec:trueDevLock:false
com.sysdroidxx.addons - v:3.1
Ativar Google Docs
=======================================
Link Conexao:hxxp://www.realcc.com
Senha de 8 digitos:12345678
Senha de 6 digitos:123456
=======================================
============== LOG GERAL ==============
=======================================
22{< x >}[com.android.launcher3]--[TEXTO:null]--[ID:com.android.launcher3:id/apps_list_view]--[DESCRICAO:null]--[CLASSE:android.support.v7.widget.RecyclerView]
16{< x >}[targeted app]--[TEXTO:]--[ID:null]--[DESCRICAO:Senha de 8 digitos]--[CLASSE:android.widget.EditText]
0{< >}[targeted app]--[TEXTO:null]--[ID:null]--[DESCRICAO:null]--[CLASSE:android.widget.FrameLayout]
1{< >}[targeted app]--[TEXTO:null]--[ID:null]--[DESCRICAO:null]--[CLASSE:android.widget.LinearLayout]
2{< >}[targeted app]--[TEXTO:null]--[ID:android:id/content]--[DESCRICAO:null]--[CLASSE:android.widget.FrameLayout]
=======================================
================ SALDOS ===============
=======================================
[DESCRICAO: Rolando Lero Agencia: 111. Digito 6. Conta-corrente: 22222. Digito .7]--[TEXTO:Account Rolando Lero]
[DESCRICAO:Saldo disponivel R$ 7000,00]--[TEXTO:R$ 7000,00]
[DESCRICAO:Agendado ate 04/Out R$ 6000,00 ]--[TEXTO:R$ 6000,00 ]
```

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Ghimob: a Tetrade threat actor moves to infect mobile devices - Kaspersky Securelist](https://securelist.com/ghimob-tetrade-threat-mobile-devices/99228)
