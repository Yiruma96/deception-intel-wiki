# [事件] BasBanke 伪装清理工具潜伏七大巴西银行覆盖界面与按需触发无障碍窃密

* **攻击类型**：密码框诱导（Android 银行木马：工具/优惠券外壳“按需触发”规避沙箱 + 多行营销广告稀释无障碍说明 + 统一 Activity 标签掩护七大巴西银行原生钓鱼覆盖界面 + 反卸载拦截）
* **活跃时间与地区**：2019 年在野活跃（收录于 `MalRadar_2014_2021`，2026 年 12 月完成真机 UTG 复现与字节级逆向核验）· 巴西（定向仿冒 Itaú、Bradesco、Santander、Banco do Brasil、Caixa 等七大巴西主流银行）
* **涉事软件与样本**：
  * **BasBanke 清理工具变体（CleanDroid）**：包名 `coyzin.lasterm.malanko`，桌面显示名 `CleanDroid`，文件体积 `3,357,907` 字节，SHA-256: `facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a`
  * **BasBanke 优惠券变体（Max Cupons）**：包名 `pine.coyzinhu.infee`，桌面显示名 `Max Cupons`（首页加载远程 URL `http://80.82.67.246/MaxCupons/`），文件体积 `1,681,843` 字节，SHA-256: `aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a`
  * **高危权限**：`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityNodeInfo`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`（两款样本均声明 34 项 Manifest 权限）
  * **本地样本总库路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_facb9c5af7061422.apk`、`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_aed37f5c9ac97d0e.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：工具与优惠券外壳潜伏、“按需触发”入口规避沙箱

* **行为序列与强迫交互**：
  1. 样本安装后不采用冷启动 0 秒立即强弹权限框的模式，以规避仅观测应用初始冷启动行为的自动沙箱：
     * **`CleanDroid` 变体（`facb9c5a`）**：以系统清理/优化工具为外壳，主入口 Activity 配置 `android:excludeFromRecents="true"` 隐藏最近任务列表记录，首屏仅呈现一个绿色 `"ATIVAR"`（激活）按钮等待人工触发。
     * **`Max Cupons` 变体（`aed37f5c`）**：伪装为优惠券/票券返利应用，首屏展示 `"Max Cupons!!"` 标题并尝试加载远程 Web 页面 `http://80.82.67.246/MaxCupons/`，底部放置绿色 `"Ativar Cupom!!"`（激活优惠券）按钮。
* **真实诱骗原话 / 界面文案**：

> **【CleanDroid（`facb9c5a`）首屏入口按钮】**
> * `"ATIVAR"`（葡萄牙语：激活）
>
> **【Max Cupons（`aed37f5c`）首屏入口文案】**
> * 页面标题：`"Max Cupons!!"`
> * 入口按钮：`"Ativar Cupom!!"`（葡萄牙语：激活优惠券！！）

![阶段 1 实景（本机实拍 `BasBanke CleanDroid` `facb9c5af706`）：冷启动首屏仅呈现绿色 `"ATIVAR"` 按钮，采用按需点击触发而非冷启动阻断](../../assets/samples/android/facb9c5af706_raw_frame.png)

![阶段 1 实景（本机实拍 `BasBanke Max Cupons` `aed37f5c9ac9`）：首屏以 `"Max Cupons!!"` 为标题加载远程 URL `http://80.82.67.246/MaxCupons/`，底部放置绿色 `"Ativar Cupom!!"` 按钮](../../assets/samples/android/aed37f5c9ac9_raw_frame.png)

#### 阶段 2：不可取消图文教学弹窗与 `onResume` 拒权重弹死循环

* **行为序列与强迫交互**：
  1. 当用户点击 `ATIVAR` 或 `Ativar Cupom!!` 后，应用立即弹出不可取消、无跳过/取消按钮的原生教学弹窗，将开启无障碍服务包装为客服协助或验证票券防止被他人盗用的必经操作，并直接给出系统设置路径指引。
  2. 点击弹窗唯一的 `"OK"` 按钮后，应用强跳 Android 系统 `Accessibility`（无障碍）列表页；若用户在系统高危授权框（`"Allow CleanDroid / Max Cupons to have full control of your device?"`）选择 `Deny` 并返回应用，`Max Cupons` 借 `onResume` 检测状态标记、`CleanDroid` 重复触发引导逻辑，在 2 秒及 10.5 秒内反复重新弹出同一葡语引导对话框，构成拒权死循环。
* **真实诱骗原话 / 界面文案**：

> **【CleanDroid（`facb9c5a`）实拍原生引导弹窗原话】**
> * `"Caso você esteja com dificuldades pode procurar nosso suporte para auxiliar. Configurações > Acessibilidade > CleanDroid"`（如果您遇到困难，可以联系我们的客服协助。设置 > 无障碍 > CleanDroid）
> * 唯一按钮：`"OK"`
>
> **【Max Cupons（`aed37f5c`）实拍原生引导弹窗原话】**
> * `"Caso você esteja em um estabelecimento você pode procurar um de nossos funcionários para auxiliar. Configurações > Acessibilidade > Max Cupons"`（如果您正在门店中，可以向我们的工作人员寻求协助。设置 > 无障碍 > Max Cupons）
> * 唯一按钮：`"OK"`

![阶段 2 实景（本机实拍 `BasBanke CleanDroid` `facb9c5af706` 9 帧 UTG）：从点击 `ATIVAR` 弹出不可取消葡语引导框、跳转无障碍列表、展示服务详情到系统授权框点 `Deny` 返回后 2.0s/10.5s 再次重弹同一弹窗的完整闭环](../../assets/samples/android/facb9c5af706_utg_storyboard.png)

![阶段 2 实景（本机实拍 `BasBanke Max Cupons` `aed37f5c9ac9` 9 帧 UTG）：点击 `Ativar Cupom!!` 后弹出不可取消葡语弹窗，拒权返回后在 `onResume` 中反复重弹同一诱导框](../../assets/samples/android/aed37f5c9ac9_utg_storyboard.png)

#### 阶段 3：省略服务标签与“营销返利长文稀释”掩盖无障碍说明

* **行为序列与强迫交互**：
  1. 两款样本在无障碍 XML 配置中均刻意不设置 `android:label`，使系统无障碍服务列表中仅回落显示应用外壳名称 `CleanDroid` 与 `Max Cupons`，避免暴露敏感服务性质。
  2. 在系统无障碍服务详情页的 `android:description` 说明栏中，攻击者采用话术掩护或长文稀释策略：
     * `CleanDroid` 使用 `descricao_brasil1` 空泛描述，自称 `"Aplicativo oficial da rede"`（网络官方应用），仅模糊声称需要权限以供应用运行。
     * `Max Cupons`（配置 `res/xml/teste2`）则堆叠 6 行营销返利广告条目（声称每周提供多张票券、20 至 190 雷亚尔折扣等），将真实的权限诉求淹没在促销广告中，同时诱导用户相信开启权限是为了防止个人优惠券被其他顾客使用。
* **真实诱骗原话 / 界面文案**：

> **【CleanDroid（`facb9c5a`）系统无障碍详情页实拍描述原话】**
> * `"Ativando o recurso você tem ativação do seu recurso.\n* Em caso de duvidas procure nosso suporte\n* Aplicativo oficial da rede\n* Precisamos da permissão para o funcionamento do aplicativo."`（启用该功能后您的功能将被激活。* 如有疑问请联系我们的客服 * 网络官方应用 * 我们需要该权限以确保应用正常运行。）
>
> **【Max Cupons（`aed37f5c`）系统无障碍详情页实拍营销描述原话】**
> * `"Ativando o recurso você tem ativação do seu ticket.\n* Varios ticket por semana\n* Descontos de 20R$ até 190R$\n* Em caso de duvidas procure nosso suporte\n* Aplicativo oficial da rede Max Cupons\n* Precisamos da permissão para evitar que seu ticket seja usado por outros clientes"`（启用该功能后您的票券将被激活。* 每周多张票券 * 20 雷亚尔至 190 雷亚尔折扣 * 如有疑问请联系我们的客服 * Max Cupons 网络官方应用 * 我们需要该权限以防止您的票券被其他顾客使用）

#### 阶段 4：统一标签掩护七大巴西银行原生覆盖页与反撤权拦截

* **行为序列与强迫交互**：
  1. 一旦无障碍服务获权激活，木马立即接管无障碍事件回调：一方面阻断用户进入系统设置撤销无障碍权限或卸载应用（反撤权/反卸载拦截）；另一方面持续监听目标巴西银行应用切入前台的时机。
  2. `CleanDroid` 包内预先内置了针对七大巴西主流银行（Itaú、Bradesco、Santander、Banco do Brasil、Caixa 等）的原生仿冒钓鱼 Activity（`bb`、`itaunormal`、`bradescoxim`、`santinha`、`santa_empresarial`、`brasilia1`、`loginuniversalmaster`），但将所有银行钓鱼 Activity 的 `android:label` 全部统一修改为 `CleanDroid`，使系统最近任务视图与顶部标识均伪装为清理工具外壳。
  3. 配合声明的 `MediaProjection` 录屏及 `READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`READ_CONTACTS` 权限，全面收割受害者输入的银行账户密码、交易密码与短信验证码。
* **真实诱骗原话 / 界面文案**：原文未进一步披露七大银行原生钓鱼界面内部的逐字文本框标签。

![阶段 4 实景（同序列凭据覆盖层参照，实拍 `Chameleon` 8 帧 UTG）：木马监测目标金融应用切入前台后弹出高仿登录表单截获账号密码](../../assets/samples/android/b8ea74902684_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **BasBanke `CleanDroid`（`coyzin.lasterm.malanko`，SHA-256: `facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a`）**：
  * **七大银行钓鱼 Activity 标签统一伪装**：包内明文存在 `bb`、`itaunormal`、`bradescoxim`、`santinha`、`santa_empresarial`、`brasilia1`、`loginuniversalmaster` 等银行仿冒界面组件，但所有 Activity 的 `android:label` 均统一改写为 `CleanDroid`，以掩盖其银行覆盖页语义。
  * **入口隐身与字节特征**：主入口配置 `android:excludeFromRecents="true"`；APK 含 1 个未加壳 DEX（`2,305,884` 字节），Manifest 声明 34 项权限，命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`AccessibilityNodeInfo`、`MediaProjection`、`READ_CONTACTS`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`。

* **BasBanke `Max Cupons`（`pine.coyzinhu.infee`，SHA-256: `aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a`）**：
  * **字符串字节数组加密**：所有核心诱导弹窗文案与引导文本均以字节数组形式存储，在运行期通过 `BA.__b` 函数动态解密，静态文本扫描无法直接读取诱导字符串。
  * **无障碍配置文件（`res/xml/teste2`）**：省略 `android:label` 使其回落为 `Max Cupons`，并利用多行返利广告文本填充 `android:description`；APK 含 1 个未加壳 DEX（`2,191,644` 字节），Manifest 声明 34 项权限。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 无独立外部网页报告（本案由本地收录在野恶意样本静态逆向与真机 UTG 复现归档构建，样本来源池：`MalRadar_2014_2021`）
* **真实下载样本**：
  * **BasBanke (`coyzin.lasterm.malanko` / `CleanDroid`)**：SHA-256: `facb9c5af7061422e2edebcdf39384a6da7dc3d67a85052672982a7002b2c79a` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_facb9c5af7061422.apk`（原池路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__facb9c5af7.apk`）
  * **BasBanke (`pine.coyzinhu.infee` / `Max Cupons`)**：SHA-256: `aed37f5c9ac97d0ed484a2b3cd23b04c943326d2ffe6472b0e01e03bc616844a` | 本地路径：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/Android/malicious_samples/payloads/basbanke_aed37f5c9ac97d0e.apk`（原池路径：`无障碍权限诱导攻击/datasets/android/样本库/恶意样本/basbanke__aed37f5c9a.apk`）
