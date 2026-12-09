# [事件] MITRE ATT&CK Android 通话控制技术规范（2026-05 更新）：通话权限滥用与无权拨号交互劫持机制

* **攻击类型**：MITRE ATT&CK 战术类别涵盖 Collection（信息收集）、Impact（影响）与 Command and Control（命令与控制），对应 Call Control（通话控制）机制；涵盖通话控制权限滥用及无权限拨号接口配合输入注入（Input Injection）。
* **活跃时间与地区**：规范创建于 2021-09-20，最后更新于 2026-05-12（v1.2）；适用平台为 Android（全球范围）。原文收录 17 个恶意软件家族实证案例，未披露具体发案数或涉案金额。
* **涉事软件与样本**：
  * 恶意家族（原文披露）：`Android/SpyAgent`、`AndroRAT`、`Anubis`、`BRATA`、`BusyGasper`、`CarbonSteal`、`Chameleon`、`Crocodilus`、`DocSwap`、`Drinik`、`Escobar`、`Fakecalls`、`GodFather`、`Monokle`、`SpyC23`、`TangleBot`、`VajraSpy`（原文未披露包名、签名证书或样本哈希，无本地样本归档）。
  * 涉事权限与系统接口：`ANSWER_PHONE_CALLS`、`CALL_PHONE`、`PROCESS_OUTGOING_CALLS`、`MANAGE_OWN_CALLS`、`BIND_TELECOM_CONNECTION_SERVICE`、`WRITE_CALL_LOG`；`ConnectionService`、`CallScreeningService` 及无需权限的 `Intent.ACTION_DIAL`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：通话权限获取或无权入口准备

* **行为序列与强迫交互**：
  1. 恶意应用向用户申请一项或多项通话控制相关权限（覆盖接听、直接外拨、监控或重定向去电、自托管通话连接或修改通话记录），或引导用户更改系统默认通话处理程序。
  2. 在未获上述高危权限时，应用亦可准备通过无需特殊权限的 `Intent.ACTION_DIAL` 启动拨号流程。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：未授权呼叫控制与通话拦截

* **行为序列与强迫交互**：
  1. 获权应用可在不经过系统拨号界面的情况下直接外拨（如 `AndroRAT`、`Anubis`、`DocSwap`、`Escobar`、`GodFather`、`VajraSpy`），或对通话实施阻断与转发（如 `Crocodilus` 开启呼叫转移，`Drinik` 利用 `CallScreeningService` 静默拦截来电，`TangleBot` 发起与阻断通话）。
  2. 无通话权限应用通过 `Intent.ACTION_DIAL` 跳转拨号盘并预填号码，再结合输入注入（Input Injection）代为触发呼叫；`CarbonSteal` 可静默接听来电以实现音频监听，`Monokle` 可接收特定控制号码指令，`BusyGasper` 则在特定号码呼出时打开隐藏菜单。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：界面掩盖、痕迹擦除与防御缓解

* **行为序列与强迫交互**：
  1. 部分家族通过视觉与听觉掩盖干扰受害者察觉，例如 `Fakecalls` 中断真实通话并展示伪造通话界面（含外拨与来电伪造），`BRATA` 将铃声音量置零并覆盖空白屏幕遮挡来电。
  2. 恶意软件可进一步调用 `WRITE_CALL_LOG` 权限修改或删除通话记录以隐匿异常通话；缓解措施主要包括审慎授权通话权限、避免将默认通话处理程序切换为未知应用，以及在端侧审计敏感权限并监测缺乏用户交互的异常通话 API 调用与日志篡改行为。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Call Control, Technique T1616 - Mobile | MITRE ATT&CK](https://attack.mitre.org/techniques/T1616)
