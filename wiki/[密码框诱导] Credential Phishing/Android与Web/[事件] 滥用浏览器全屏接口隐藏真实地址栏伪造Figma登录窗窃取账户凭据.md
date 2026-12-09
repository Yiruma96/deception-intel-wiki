# [事件] 滥用浏览器全屏接口隐藏真实地址栏伪造Figma登录窗窃取账户凭据

* **攻击类型**：浏览器全屏 API 视觉欺骗钓鱼（Fullscreen Browser-in-the-Middle / Fullscreen BitM 与 WebGL GPU 冻结 + Keyboard Lock 全屏锁屏伪造）
* **活跃时间与地区**：2021 年（University of Salento 首次披露 BitM 技术）至 2024年5月–2026年3月（SquareX Labs 2025年5月22日披露 Fullscreen BitM 及 Safari 全屏无提示问题；Certitude Consulting 于 2024年5月向 Chromium 与 Mozilla 披露全屏 GPU 冻结锁屏链，并于 2026年3月26日公开细节）· 全球跨平台（Chrome、Firefox、Edge、Safari 均受 Fullscreen API 机制影响）
* **涉事软件与样本**：
  * **受影响浏览器与标准接口**：Safari（`requestFullscreen()` 无横幅警告，仅一闪而过的 swipe 动画，厂商回复 `wontfix`）、Google Chrome / Microsoft Edge / Mozilla Firefox（存在约 4 秒短暂全屏提示，但可被深色模式混淆或被 WebGL 着色器卡死隐藏）；涉及浏览器原生接口 `Fullscreen API`（`Element.requestFullscreen()` / `exitFullscreen()`）、`WebGL API`、`Keyboard Lock API` 及 `Google One Tap` iframe
  * **仿冒目标与托管基础设施**：Figma（设计协作 SaaS 演示案例）、Windows 系统锁屏 / Microsoft 365 / VPN / Bitlocker PIN、Steam / Counter-Strike 2（传统 BitB/BitM 对比实案，被盗 Steam 账号在 `playerauctions[.]com/steam-account/` 黑市售价最高达 30 万美元）；父钓鱼页常托管于企业白名单云服务如 AWS、Vercel；远控渲染端采用 `noVNC` 等浏览器内嵌远程桌面客户端

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：恶意广告或诱饵互动引流至仿冒载体页

* **行为序列与强迫交互**：
  1. **变体 A（Fullscreen BitM 仿冒 Figma，SquareX Labs）**：攻击者投放虚假 Google 搜索广告（malvertising），将目标用户引流至托管在 AWS、Vercel 等常见企业白名单域名的恶意网页（借此绕过企业 SASE/SSE 与安全 Web 网关 SWG 的域名拦截），页面外观高度仿冒在线设计平台 Figma；同时攻击者在后台预先打开一个处于最小化、不可见状态的 BitM 远程浏览器窗口。
  2. **变体 B（WebGL 冻结伪造系统锁屏，Certitude Consulting）**：受害者访问恶意站点时，页面首先展示互联网上极常见的“Cookie 同意弹窗（cookie consent dialog）”，诱导用户习惯性点击“接受”或“拒绝”按钮，借此完成浏览器要求的“瞬时用户激活（transient user activation）”。
  3. **传统基线对照（Steam / CS2 赠品，SquareX 引述 Silent Push 与 No Text to Speech 实案）**：攻击者在 YouTube 发布虚假《反恐精英 2》皮肤/加密货币赠品宣传视频，或在热门主播视频与游戏 Discord 频道评论区散布钓鱼链接及二维码，诱导玩家进入包含 `"Get the Card"` 按钮的假 Steam 网站。
* **真实诱骗原话 / 界面文案**：

> **【仿冒载体页核心诱导按钮文案】**
> * Figma 全屏 BitM 场景：伪造官网界面中的常规 `"Log in"`（“登录”）按钮
> * 传统 Steam 赠品场景：假 Steam 网站中的 `"Get the Card"`（“领取卡片”）按钮
> * 伪造 Windows 锁屏场景：常见博客/文章页面遮罩层的 Cookie 同意弹窗（Accept / Decline cookies）

#### 阶段 2：借正常按钮点击触发全屏接口并遮蔽恶意地址栏

* **行为序列与强迫交互**：
  1. 在 Fullscreen BitM 场景中，当受害者点击高仿 Figma 页面上的 `"Log in"` 按钮时，该点击事件即满足了浏览器的瞬时用户激活校验——所有主流浏览器均未限制触发 `requestFullscreen()` 的网页元素类型或文案。脚本随即将预先隐藏的 BitM 窗口调用 `requestFullscreen()` 切入全屏状态。
  2. 进入全屏后，BitM 窗口完全覆盖原始父窗口，传统 BitM/BitB 弹窗暴露在父窗口顶部地址栏中的可疑域名被彻底遮挡，安全意识较强的用户在输入凭据前也看不到任何异常 URL。
  3. **跨浏览器提示差异（SquareX 披露）**：Firefox 与 Chrome/Edge 在进入全屏时会显示持续约 4 秒的提示横幅（且攻击者可通过深色模式或与提示框相近的配色方案弱化其可见性）；而 **Safari 浏览器**在调用 `requestFullscreen()` 时没有任何提示文字横幅，仅有一道极不显眼且用户通常不会联想到“网页全屏”的滑动（swipe）动画，导致几乎零视觉警示。
  4. **WebGL GPU 冻结隐藏横幅（Certitude 披露）**：为消除 Chrome/Firefox 中的退出全屏提醒，恶意站点在调用 `Element.requestFullscreen()` 前先在页面渲染视觉噪点（noise），随即通过 WebGL 片元着色器执行高复杂度循环耗尽 GPU 资源，使整个系统画面卡死数秒甚至触发显卡驱动短暂重置；待浏览器默认的“按 Esc 退出全屏”横幅超时消失后再释放 GPU，令受害者自然以为“刚才显卡驱动崩溃恢复，导致 Windows 注销并回到了系统锁屏”。
* **真实诱骗原话 / 界面文案**：

> **【浏览器系统级全屏提示（被攻击者弱化或冻结隐藏）】**
> * 原生提示逻辑参考：`"Exit Fullscreen"` / `"Hold Esc to exit"`（当同时滥用 Keyboard Lock API 时提示需长按 Esc 数秒，但在 GPU 冻结期间该横幅已不可见）

#### 阶段 3：全屏呈现真实远控登录页或伪造个性化系统锁屏

* **行为序列与强迫交互**：
  1. **Figma 全屏 BitM 登录窃密**：全屏 BitM 窗口内嵌攻击者控制的远程浏览器（如 `noVNC` 客户端），直接加载 **真实的 Figma 官方网站登录页**，视觉、TLS 证书与交互逻辑与真站完全一致；由于底层网络流量由远端攻击者浏览器发起，受害者本地安全网关（SWG）与 EDR 均无恶意网络载荷告警。
  2. **Windows 锁屏与 Google One Tap 信息嫁接**：在全屏假 Windows 锁屏中，攻击者无需事先知道受害者姓名和头像——通过在页面嵌入两个同源策略隔离的 `Google One Tap` 登录提示框 iframe，利用 CSS 容器裁切、`border-radius` 圆角与 `scale` 放大把受害者已登录 Google 账号的头像无缝镶嵌进锁屏头像框；再使用 CSS `filter`（`invert` 与 `brightness`）将灰底黑字的 Google 用户名反转为黑底白字，配合 `mix-blend-mode: screen` 消除黑色背景并叠加在锁屏壁纸上方，伪造出“自带本人真实头像与用户名”的逼真锁屏。
  3. **Keyboard Lock API 阻断逃生路径**：Certitude 链路进一步调用 `Keyboard Lock API` 接管键盘事件，使 `Alt+Tab` 等常规系统切屏快捷键全部失效，受害者必须长按 `Esc` 键数秒才能退出全屏（由于提示横幅已被 GPU 冻结隐藏，受害者完全不知情，从而只能输入密码解锁）。
* **真实诱骗原话 / 界面文案**：

> **【高仿个性化界面伪装元素（Certitude 场景）】**
> * 借由嵌套 Google One Tap iframe 视觉裁剪透出的真实用户名与提示语，例如：`"Continue as [username]"` 中的用户真实姓名及关联头像，配合高仿 Windows 登录输入框或模拟蓝屏重启后的 Bitlocker PIN 输入界面。

#### 阶段 4：凭据实时收割与同会话多 SaaS 横向接管

* **行为序列与强迫交互**：
  1. 在 Figma 全屏 BitM 场景中，受害者在攻击者远程浏览器展示的真实 Figma 界面中输入账号密码并完成认证（包含后续交互式 MFA），全程毫无异常感知；随后受害者甚至会在该远程浏览器中正常开展 Figma 设计工作，并顺手新建标签页登录其他企业 SaaS 应用，所有凭据、会话 Cookie 与敏感业务数据均实时处于攻击者完全控制和监控之下。
  2. 在全屏 Windows 锁屏/BSOD 场景中，一旦受害者输入 Windows 登录密码或 Bitlocker PIN，攻击者即可同步获得其 Windows 账户访问权（进而波及 M365 邮箱、企业 VPN 等关联资产）。
  3. 在传统 Steam BitB/BitM 对比案例中，被盗 Steam 账号密码被立即汇总并挂牌至 `playerauctions[.]com/steam-account/` 等黑市渠道高价变现（最高单账号估值达 30 万美元）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段额外诱骗文案；此阶段界面表现为正常登录成功后的真实 Figma 工作区或持续的仿冒系统引导。

---

### 真实样本静态逆向与代码对抗特征

1. **Fullscreen API 无约束用户激活滥用（SquareX Labs）**：
   任何点击（如伪装的 `"Log in"` 或 Cookie 确认按钮）均可作为瞬时用户激活触发全屏遮蔽父窗口地址栏：
   ```javascript
   const elem = document.getElementById("elephant-video");
   if (elem.requestFullscreen) {
   elem.requestFullscreen();
   }
   ```
   SquareX 指出，截至 2025年5月披露时，Safari 浏览器调用 `requestFullscreen()` 无任何文本提示横幅（仅存在极易被忽略的 `swipe` 动画），且 Apple 回复称属于预期行为（`wontfix`）。

2. **WebGL GPU 资源耗尽冻结着色器（Certitude Consulting）**：
   在触发全屏的同时在 WebGL `<canvas>` 上运行高开销片元着色器，于浏览器全屏提醒横幅出现的数秒内锁死图形管线：
   ```glsl
   const srcFragment = `
   precision highp float;

   void main(){
     float res = 0.0;
     const int loops = ##LOOPS##;
     for(int a=0; a<loops; a++){
       for(int b=0; b<loops; b++){
         res += 0.1;
         if(res > gl_FragCoord.x || res > gl_FragCoord.y){
           res = 0.0;
         }
       }
     }
     gl_FragColor = vec4(gl_FragCoord.x/400.0, res, gl_FragCoord.y/400.0, 0.3);
   }`;
   ```

3. **CSS 视觉裁剪与混合模式绕过同源策略读取隐私界面的视觉效果（Certitude Consulting）**：
   * 尽管同源策略（SOP）禁止父页面通过 JS 读取 `Google One Tap` iframe 内部 DOM 的用户名与邮箱，攻击者可通过两个重叠裁剪的 `iframe` 结合 `border-radius`、`transform: scale(...)` 单独暴露用户头像。
   * 对用户名文本区域应用 CSS `filter: invert(...) brightness(...)` 将白底灰字反转为黑底白字，再叠加 `mix-blend-mode: screen` 使黑色背景透明化，直接融合成 Windows 锁屏壁纸上的白色登录用户名。
   * 联合调用 `Keyboard Lock API` 拦截 `Alt+Tab` 等切换快捷键并要求长按 `Esc` 才可退出全屏（Certitude 于 2024年5月同时通报 Chromium 与 Mozilla，截至 2026年3月公开时仍未给出修复排期）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Safari Vulnerability Enables Attackers to Steal Credentials with Fullscreen BitM Attacks - SquareX Labs](https://labs.sqrx.com/fullscreen-bitm-f2634a91e6a5)
  * [Abusing Modern Browser Features for Phishing - Certitude Consulting](https://certitude.consulting/blog/en/abusing-modern-browser-features-for-phishing)
