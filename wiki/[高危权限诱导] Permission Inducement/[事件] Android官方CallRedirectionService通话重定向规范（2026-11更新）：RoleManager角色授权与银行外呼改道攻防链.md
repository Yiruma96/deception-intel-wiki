# [事件] Android 官方 `CallRedirectionService` 通话重定向规范（2026-11 更新）：`RoleManager` 角色授权与银行外呼改道攻防链

- **追踪批次**：`Hop-172A`
- **涉及地区**：全球（Android 10+ 官方 Telecom 框架规范）
- **披露/更新时间**：2026-11-19
- **§0 准入自检**：满足 §0 准入要求：基于 Android Developers 2026-11-19 官方文档，厘清 `CallRedirectionService`、`BIND_CALL_REDIRECTION_SERVICE` 与 `RoleManager` 通话重定向角色弹窗机制，剖析黑产借角色诱骗劫持银行外呼的技术底座与防护边界。

## 1. 机制与诱骗面综述

2026 年 11 月 19 日更新的 Android Developers 官方文档系统规范了 Android 10 及以上版本的外呼通话管理机制：系统已废弃旧版 `ACTION_NEW_OUTGOING_CALL` 广播，全面由 **`CallRedirectionService`** API 接管。第三方应用若要修改、取消或重定向用户的呼出电话（调用 `redirectCall()` 或 `cancelCall()`），必须在 Manifest 声明 `android.permission.BIND_CALL_REDIRECTION_SERVICE` 并通过 `RoleManager` 向用户弹出系统级“通话重定向角色”确认对话框。在金融语音钓鱼（Vishing）场景中，该角色与默认拨号器角色成为木马静默将银行官方客服号码改道至诈骗坐席的核心合规接口。

## 2. 端侧四阶段交互链

1. 阶段 1（来电增强/省钱拨号借口诱导）：恶意应用伪装为“智能防骚扰拨号”“国际低费率 VoIP”或“银行安全专线插件”，在启动时触发 `RoleManager` 通话重定向角色弹窗。
2. 阶段 2（获取 `CallRedirectionService` 拦截权）：一旦受害者在诱导话术下点击同意授予角色，恶意服务即正式挂接至系统所有外呼通话前置处理管道。
3. 阶段 3（银行官方号码静默改道）：当受害者警惕受骗并主动拨打银行卡背面官方客服电话核实时，`onPlaceCall()` 命中银行号码黑名单，调用 `redirectCall()` 将呼叫静默转接至诈骗团伙号码。
4. 阶段 4（配合假通话 UI 掩盖转接痕迹）：结合高仿原生通话界面或无障碍能力继续显示真实银行号码，使受害者深信正在与真银行客服对话并交出动态口令。

## 3. 核心要点提炼

- 角色弹窗成为关键防线：Android 10+ 虽收紧了后台静默广播拦截，但通过 `RoleManager` 一次角色授权即可合法接管全局外呼重定向。
- 专克受害者“主动回拨核实”：普通反诈宣教常建议用户“挂断可疑来电，自己打银行卡背面电话核实”，而 `CallRedirectionService` 劫持恰恰精准击穿这条防线。
- 权限声明特征清晰：非运营商/知名 VoIP 应用声明 `BIND_CALL_REDIRECTION_SERVICE` 并频繁调用 `RoleManager` 请求通话角色属极高风险信号。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（System Guard / 行为图谱）**：对非系统/非可信通讯应用声明 `BIND_CALL_REDIRECTION_SERVICE` 或请求 `ROLE_CALL_REDIRECTION`/`ROLE_DIALER` 且在运行期改写金融客服外呼目标号码的行为实时拦截。
- **HSDR（高敏权限动态收敛）**：在 `RoleManager` 弹出通话重定向或默认拨号器授权框时，对侧载或低信誉应用叠加不可忽视的“该应用可篡改您拨打的银行/警方电话”强警示。
- **page-tagger**：识别应用内诱导用户点击同意“默认拨号/通话重定向角色”的伪装引导页与假银行通话界面。
- **3B Agent**：比对用户实际拨号意图（银行/政务官方短号）与最终被重定向的目标号码归属，发现跨号段静默改道立即挂断并弹窗告警。

## 5. 一手验证来源

- [通話をリダイレクトする (CallRedirectionService) - Android Developers](https://developer.android.com/develop/connectivity/telecom/dialer-app/redirect-a-call?hl=ja)
