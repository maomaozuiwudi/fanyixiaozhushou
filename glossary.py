GLOSSARY = {
    # ============================================================
    # === Claude Code ===
    # ============================================================
    "/help": "查看Claude Code所有可用命令",
    "/clear": "清空当前对话，重新开始",
    "/compact": "压缩上下文，释放token空间",
    "/config": "修改Claude Code设置（主题/权限等）",
    "/memory": "打开记忆文件，编辑持久化记忆",
    "/tasks": "查看当前任务列表和进度",
    "/permissions": "管理工具权限（允许/拒绝bash等）",
    "/hooks": "配置事件触发脚本（提交前/保存后等）",
    "/statusline": "自定义终端底部的状态栏显示",
    "/fast": "切换快速模式（速度快但思考少）",
    "/plan": "开启规划模式，先设计方案再写代码",
    "/review": "审查当前分支的代码变更",
    "/loop": "设置定时重复执行的任务",
    "/init": "为当前项目生成CLAUDE.md说明文件",

    "EnterPlanMode": "进入规划模式，先分析再动手",
    "ExitPlanMode": "提交规划方案给用户审核",
    "AskUserQuestion": "弹窗询问用户选择（多选/单选）",
    "Read": "读取文件内容并显示",
    "Write": "创建或覆盖写入文件",
    "Edit": "精确替换文件中的指定文本",
    "Grep": "在代码中搜索匹配的内容",
    "Glob": "按文件名模式查找文件",
    "Bash": "执行终端命令（安装依赖/运行脚本等）",
    "Task": "创建或更新任务进度追踪",
    "Agent": "创建子代理独立执行复杂任务",
    "WebSearch": "在网络上搜索最新信息",
    "WebFetch": "抓取指定网页内容并分析",
    "NotebookEdit": "编辑Jupyter笔记本的内容",

    "context window": "对话能记住的最大内容量",
    "token": "文字计量单位，约0.75个英文单词",
    "prompt caching": "缓存重复内容，省token加速响应",
    "sandbox": "隔离执行环境，防止操作影响系统",
    "worktree": "Git工作树，独立分支并行开发",
    "thinking": "模型的内部推理过程（可展开查看）",
    "plan mode": "规划模式，先设计再编码",
    "task list": "任务列表，追踪每个模块的完成状态",
    "memory file": "记忆文件，跨会话保存偏好和上下文",

    # ============================================================
    # === VS Code 命令面板 ===
    # ============================================================
    "command palette": "搜索并执行任意VS Code命令",
    "quick open": "输入文件名快速打开文件",
    "go to file": "按文件名搜索并打开",
    "go to line": "输入行号跳转到指定位置",
    "go to symbol": "搜索当前文件中的函数/类/变量",
    "go to definition": "跳转到函数或类的定义源码",
    "go to declaration": "跳转到变量或类型的声明位置",
    "go to implementation": "跳转到接口的具体实现代码",
    "go to references": "查看所有调用这个函数的地方",
    "find all references": "列出所有引用了这段代码的位置",
    "peek definition": "不跳转，弹窗预览函数源码",
    "peek references": "不跳转，弹窗预览引用列表",

    "format document": "自动整理代码缩进、空格和换行",
    "format selection": "只格式化选中的代码片段",
    "rename symbol": "修改函数/变量名，所有引用处同步更新",
    "change language mode": "切换当前文件的编程语言类型",
    "trim trailing whitespace": "删除每行末尾多余的空白字符",
    "toggle comment": "注释/取消注释当前行",
    "block comment": "用 /* */ 包裹选中的代码块",
    "line comment": "用 // 注释当前行",
    "fold": "折叠这段代码，隐藏细节",
    "unfold": "展开折叠的代码",
    "fold all": "折叠文件中所有代码块",
    "unfold all": "展开文件中所有折叠区域",
    "indent": "增加缩进（向右移动代码）",
    "outdent": "减少缩进（向左移动代码）",
    "move line up": "把当前行上移一行",
    "move line down": "把当前行下移一行",
    "duplicate line": "复制当前行到下一行",
    "delete line": "删除当前行",
    "insert line above": "在上方插入一个空行",
    "insert line below": "在下方插入一个空行",
    "select all": "选中文件全部内容",
    "select word": "选中光标所在的单词",
    "select line": "选中当前整行",
    "expand selection": "智能扩大选中范围",
    "shrink selection": "缩小选中范围",
    "multi cursor": "在多个位置同时编辑",
    "add cursor above": "在上方相同列添加一个光标",
    "add cursor below": "在下方相同列添加一个光标",

    "find": "在当前文件搜索关键字",
    "find and replace": "搜索关键字并替换为新内容",
    "find in files": "在整个项目中搜索关键字",
    "replace in files": "在整个项目中搜索并批量替换",
    "case sensitive": "区分字母大小写搜索",
    "whole word": "只匹配完整单词，不匹配包含关系",
    "regex": "使用正则表达式搜索",
    "preserve case": "替换时保持原有大小写格式",

    # === VS Code 视图/面板 ===
    "explorer": "浏览项目文件和文件夹",
    "file explorer": "浏览项目文件和文件夹",
    "source control": "Git操作：暂存、提交、推送、拉取",
    "extensions": "浏览、安装、管理插件",
    "run and debug": "启动调试模式或选择调试配置",
    "remote explorer": "管理远程服务器连接（SSH/容器）",
    "outline": "显示当前文件的结构大纲",
    "timeline": "查看文件的修改历史时间线",
    "npm scripts": "运行package.json中定义的npm脚本",
    "test explorer": "运行和查看测试用例结果",
    "problems": "显示所有错误和警告列表",
    "output": "查看各种扩展和任务的输出日志",
    "debug console": "调试时输入表达式查看变量值",
    "terminal": "打开系统终端执行命令行",
    "integrated terminal": "VS Code内置的命令行终端",
    "panel": "底部显示终端/输出/问题等面板",
    "sidebar": "左侧资源管理器/搜索/Git等侧边栏",
    "status bar": "底部蓝色状态栏，显示行号/编码/Git分支",
    "activity bar": "最左侧的图标导航栏",
    "title bar": "顶部标题栏，显示文件名和窗口控制",
    "minimap": "右侧代码缩略图，快速滚动定位",
    "breadcrumbs": "顶部面包屑导航，显示文件路径层级",
    "split editor": "并排打开两个文件编辑",
    "split editor right": "在右侧再开一个编辑窗口（并排对比编辑）",
    "split right": "在右侧再开一个编辑窗口",
    "split down": "在下方再开一个编辑窗口",
    "editor group": "管理一组编辑窗口的布局",
    "close editor": "关闭当前编辑的标签页",
    "close all": "关闭所有打开的标签页",
    "close others": "关闭除当前标签外的所有标签",
    "reopen closed editor": "重新打开刚刚关闭的标签页",

    # === VS Code 文件/窗口 ===
    "new file": "创建一个空白新文件",
    "new folder": "创建一个新文件夹",
    "new window": "新开一个VS Code窗口",
    "open file": "选择文件打开",
    "open folder": "选择文件夹作为项目打开",
    "open workspace": "打开已保存的工作区配置",
    "open recent": "打开最近访问过的项目或文件",
    "save": "保存当前文件到磁盘",
    "save as": "把当前文件另存为新位置或新名称",
    "save all": "保存所有已修改的未保存文件",
    "auto save": "自动定时保存，不用手动按Ctrl+S",
    "revert file": "放弃修改，恢复到上次保存的状态",
    "close window": "关闭当前VS Code窗口",
    "reload window": "重新加载窗口（刷新所有扩展）",
    "restart": "重启VS Code程序",
    "full screen": "最大化到全屏，隐藏标题栏",
    "zen mode": "极简编辑模式，隐藏所有UI只留编辑器",

    # === VS Code 设置 ===
    "settings": "修改VS Code所有配置项",
    "preferences": "用户偏好设置入口",
    "keyboard shortcuts": "查看和自定义所有快捷键",
    "user snippets": "创建代码片段模板，输入缩写自动展开",
    "profiles": "切换或创建不同的配置方案（工作/个人）",
    "color theme": "更换编辑器的配色方案",
    "file icon theme": "更换文件图标的样式",
    "product icon theme": "更换VS Code整体图标风格",
    "configure display language": "切换界面显示语言（英文/中文等）",
    "workspace trust": "设置是否信任当前工作区的代码",

    # === VS Code Git ===
    "stage changes": "把修改的文件加入待提交列表",
    "stage all": "把所有修改的文件加入待提交列表",
    "unstage": "从待提交列表中移除",
    "commit": "把暂存的修改提交到本地Git仓库",
    "push": "把本地提交推送到远程仓库（GitHub等）",
    "pull": "从远程仓库拉取最新代码并合并",
    "sync": "一次性执行拉取和推送",
    "fetch": "从远程获取最新信息但不合并",
    "publish branch": "把本地新建的分支推送到远程",
    "create branch": "基于当前位置创建新分支",
    "merge branch": "把其他分支的代码合并到当前分支",
    "checkout to": "切换到指定分支或提交",
    "stash": "把当前未提交的修改暂存起来",
    "pop stash": "恢复之前暂存的修改",
    "discard changes": "放弃文件的所有修改，恢复原样",
    "view diff": "查看文件修改前后的对比差异",
    "inline diff": "在编辑器中内联显示代码差异",

    # === VS Code 调试 ===
    "start debugging": "以调试模式运行程序",
    "stop debugging": "停止调试并退出程序",
    "restart debugging": "重新启动调试",
    "step over": "执行当前行，不进入函数内部",
    "step into": "进入当前行调用的函数内部",
    "step out": "执行完当前函数并返回到调用处",
    "continue": "继续运行直到下一个断点",
    "toggle breakpoint": "在当前行设置/取消暂停断点",
    "conditional breakpoint": "只有满足条件时才暂停的断点",
    "logpoint": "不暂停程序，只输出一条日志",
    "watch": "监视指定变量的值变化",
    "call stack": "显示当前函数的调用链路",
    "variables": "查看当前作用域的所有变量和值",
    "locals": "查看当前函数的局部变量",
    "globals": "查看全局变量",

    # === VS Code 任务 ===
    "run task": "选择并执行一个预设的自动化任务",
    "configure tasks": "为项目创建或编辑自动执行脚本",
    "run build task": "执行编译打包的自动化脚本",
    "run test task": "执行测试套件的自动化脚本",
    "terminate task": "强制终止正在运行的任务",
    "restart task": "重新启动正在运行的任务",

    # === VS Code 智能感知 ===
    "intellisense": "输入时自动弹出代码补全提示",
    "quick fix": "显示错误/警告的修复建议（点灯泡）",
    "auto fix": "自动修复所有可修复的问题",
    "import": "引入其他模块或包中的函数/类",
    "auto import": "自动添加缺失的import语句",
    "organize imports": "清理未使用的导入，排序import语句",
    "sort imports": "按字母顺序排列import语句",
    "refactor": "重构代码结构和命名",
    "extract method": "把选中的代码提取为独立函数",
    "extract variable": "把选中的表达式提取为变量",
    "inline variable": "把变量替换为它的值",
    "inline function": "把函数调用替换为函数体代码",
    "wrap with": "用if/try等语句包裹选中代码",

    # === VS Code 扩展 ===
    "install extension": "从插件市场搜索并安装扩展",
    "uninstall extension": "移除已安装的扩展",
    "disable extension": "禁用扩展（不删除，暂不生效）",
    "enable extension": "重新启用已禁用的扩展",
    "extension settings": "修改指定扩展的配置项",
    "recommended extensions": "系统根据当前项目推荐的扩展",
    "built-in": "VS Code自带的原生功能",

    # ============================================================
    # === 通用开发指令 ===
    # ============================================================
    "run": "启动运行程序", "execute": "执行这个命令",
    "build": "编译打包项目", "compile": "把源码编译成可执行文件",
    "deploy": "部署到服务器上线", "release": "发布新版本",
    "install": "安装依赖或软件包", "uninstall": "卸载软件包",
    "update": "更新到最新版本", "upgrade": "升级依赖版本",
    "downgrade": "降级到旧版本", "patch": "打补丁修复漏洞",
    "rollback": "回滚到上一个版本", "initialize": "初始化项目配置",
    "configure": "修改配置文件", "generate": "自动生成代码/文件",
    "scaffold": "生成项目模板骨架", "validate": "验证数据或配置是否合法",
    "test": "运行测试用例", "lint": "检查代码风格和潜在错误",
    "check": "检查格式/类型是否正确", "audit": "审计依赖安全性",
    "inspect": "深入检查内部状态", "analyze": "分析代码质量或性能",
    "profile": "分析程序性能瓶颈", "benchmark": "测量代码的运行速度",
    "optimize": "优化性能或内存占用", "monitor": "实时监控运行状态",
    "trace": "追踪函数调用链路", "log": "输出运行日志",
    "report": "生成分析报告", "export": "导出数据到文件",
    "import": "从文件导入数据", "migrate": "数据库结构迁移",
    "backup": "备份数据到安全位置", "restore": "从备份恢复数据",
    "clean": "清理临时文件和缓存", "prune": "删除不再使用的资源",
    "purge": "彻底清除数据（不可恢复）", "invalidate": "标记缓存失效，强制刷新",
    "refresh": "刷新当前页面或数据", "reload": "重新加载整个应用",
    "watch": "监听文件变化自动执行任务", "serve": "启动本地开发服务器",
    "host": "托管网站或服务", "preview": "预览最终效果",
    "render": "渲染生成最终画面或HTML",
    "transpile": "把新语法转为兼容旧浏览器的代码",
    "bundle": "把所有文件打包成一个", "minify": "压缩代码去掉空格注释",
    "obfuscate": "混淆加密代码防止反编译", "extract": "提取出指定的内容",
    "transform": "数据格式转换", "resolve": "解析依赖关系",
    "merge": "合并两个分支或文件", "split": "拆分成多个部分",
    "schedule": "设置定时执行", "dispatch": "派发事件或任务",
    "broadcast": "向所有监听者发送消息", "subscribe": "订阅事件或数据流",
    "publish": "发布事件或包", "notify": "发送通知提醒",
    "acknowledge": "确认收到消息", "timeout": "等待超时自动放弃",
    "throttle": "限制执行频率防止过载", "debounce": "等用户停止操作后再执行",
    "retry": "失败后自动重试", "fallback": "主方案失败时的备选方案",
    "circuit breaker": "连续失败后暂停请求保护服务",
    "health check": "检查服务是否正常运行", "heartbeat": "定时发送心跳信号保持连接",

    # ============================================================
    # === 编程基础 ===
    # ============================================================
    "function": "一段可复用的代码块，输入参数返回结果",
    "method": "属于某个类或对象的函数",
    "class": "定义对象属性和行为的模板",
    "object": "类的具体实例，拥有属性和方法",
    "variable": "存储数据的容器，值可以变化",
    "constant": "值固定不变的量",
    "parameter": "函数接收的输入变量",
    "argument": "调用函数时实际传入的值",
    "return": "函数执行完返回的结果",
    "value": "变量或表达式代表的数据",
    "type": "数据种类（数字/字符串/布尔等）",
    "string": "一段文本字符序列",
    "integer": "整数类型（没有小数）",
    "float": "带小数点的数字",
    "boolean": "真假值，只有true或false",
    "array": "按顺序存储的一组数据",
    "list": "可动态增减的有序数据集合",
    "dictionary": "键值对存储的数据结构，通过key查value",
    "tuple": "不可修改的固定列表",
    "set": "不重复的无序集合",
    "key": "字典中用来查找的键名",
    "index": "数组中元素的位置编号（从0开始）",
    "loop": "重复执行一段代码直到条件不满足",
    "iteration": "遍历集合中每个元素",
    "condition": "判断条件，决定走哪个分支",
    "statement": "一条完整的执行指令",
    "expression": "能被计算出一个值的代码片段",
    "operator": "执行运算的符号（+ - * / 等）",
    "syntax": "编程语言的语法规则",

    "instance": "根据类创建出的具体对象",
    "attribute": "对象身上绑定的数据变量",
    "property": "通过getter/setter访问的属性",
    "constructor": "创建对象时自动调用的初始化函数",
    "inheritance": "子类自动获得父类的属性和方法",
    "override": "子类重新定义父类的同名方法",
    "overload": "同名函数根据参数类型不同做不同处理",
    "interface": "约定类必须实现哪些方法的规范",
    "static": "属于类自身而非实例的方法或变量",
    "public": "任何地方都能访问",
    "private": "只能在类内部访问",
    "protected": "只能在类内部和子类访问",

    "callback": "把函数作为参数传给另一个函数，等时机到了调用",
    "closure": "函数内部定义的函数，能访问外部函数的变量",
    "decorator": "在不修改原函数代码的情况下给函数增加功能",
    "generator": "可以暂停和恢复的函数，按需产出数据",
    "yield": "暂停生成器并返回一个值",
    "async": "异步执行，不用等结果可以先做别的事",
    "await": "等待异步操作完成拿到结果",

    "stack": "后进先出的数据结构（像叠盘子）",
    "queue": "先进先出的数据结构（像排队）",
    "tree": "层级结构的数据组织方式",
    "node": "树或图中的每个数据点",
    "root": "树的起始节点",
    "leaf": "树的最末端节点（没有子节点）",
    "hash": "任意数据映射为固定长度的指纹",
    "pointer": "存储内存地址的变量",
    "null": "表示没有值/空对象",
    "undefined": "变量已声明但未赋值",

    "error": "程序运行时发生的错误",
    "exception": "可以被捕获和处理的异常情况",
    "warning": "可能的潜在问题，不影响运行",
    "traceback": "错误发生时显示的函数调用栈",
    "debug": "排查和修复程序中的bug",
    "breakpoint": "程序执行到此处自动暂停以便检查",
    "crash": "程序意外终止退出",
    "timeout": "操作在规定时间内未完成则放弃",
    "retry": "网络或操作失败后重新尝试",
    "failed": "操作执行失败",

    "open": "打开文件或连接", "close": "关闭文件或连接",
    "read": "从文件或流中读取数据",
    "write": "把数据写入文件或流中",
    "save": "把内存中的数据持久化保存到磁盘",
    "load": "从磁盘读取数据加载到内存",
    "delete": "删除文件或数据",
    "create": "创建新文件或对象",
    "rename": "修改文件或变量名称",
    "copy": "复制文件或数据",
    "move": "移动文件到新位置",
    "upload": "从本地上传到服务器",
    "download": "从服务器下载到本地",

    "database": "结构化存储和管理数据的地方",
    "table": "数据库中以行列存储的数据表",
    "query": "向数据库发送查询指令",
    "insert": "向数据库添加新记录",
    "update": "修改数据库中的现有记录",
    "select": "查询数据库中的记录",
    "delete": "从数据库删除记录",
    "join": "关联多张表一起查询",
    "primary key": "表中唯一标识每条记录的字段",
    "foreign key": "关联到其他表主键的字段",
    "transaction": "一组要么全成功要么全不执行的操作",
    "commit": "确认事务，保存更改",
    "rollback": "撤销事务中的所有更改",

    "request": "向服务器发送获取数据的请求",
    "response": "服务器返回的数据和状态",
    "server": "提供服务的后端程序",
    "client": "发起请求的前端或应用端",
    "host": "运行服务的主机地址",
    "port": "计算机上的服务端口号",
    "protocol": "通信双方约定的数据格式规则",
    "proxy": "代理服务器，中转请求",
    "firewall": "防火墙，拦截不安全流量",
    "domain": "网站的域名地址",
    "api": "程序之间通信的接口规范",
    "endpoint": "API的具体调用地址URL",
    "header": "HTTP请求或响应的附加元数据",
    "cookie": "浏览器存储的小数据，用于识别用户身份",
    "session": "服务器维护的用户会话状态",
    "token": "用于身份验证的令牌字符串",

    "button": "点击触发操作的按钮",
    "dialog": "弹出的小窗口，需要用户确认",
    "modal": "必须处理完才能关掉的弹窗",
    "popup": "弹出的提示框或菜单",
    "input": "文本输入框",
    "checkbox": "勾选/取消勾选的复选框",
    "dropdown": "点击展开的选项列表",
    "slider": "拖动调节数值的滑块",
    "progress bar": "显示操作进度的进度条",
    "scrollbar": "滚动页面的滚动条",
    "tab": "切换不同内容页面的标签",
    "panel": "可展开/折叠的内容区域",
    "toolbar": "放置常用操作按钮的工具条",
    "menubar": "顶部菜单栏",
    "status bar": "底部显示状态信息的栏",
    "title bar": "窗口顶部的标题栏",
    "taskbar": "Windows底部任务栏",
    "tray": "系统托盘区的小图标",
    "notification": "弹出的通知消息",
    "tooltip": "鼠标悬停时显示的提示文字",
    "context menu": "右键弹出的快捷菜单",

    "click": "鼠标点击", "double click": "鼠标双击",
    "right click": "鼠标右键点击", "drag": "按住鼠标拖动",
    "drop": "把拖动的对象放下", "hover": "鼠标悬停在上面",
    "focus": "当前输入焦点在此控件上",
    "scroll": "滚动鼠标滚轮浏览内容",
    "resize": "拖动边缘修改窗口大小",
    "minimize": "最小化到任务栏", "maximize": "最大化占满屏幕",
    "restore": "还原窗口到之前大小",
    "pin": "固定到常用位置", "unpin": "取消固定",
    "show": "显示/展开", "hide": "隐藏/收起",
    "enable": "启用（可操作状态）", "disable": "禁用（灰色不可操作）",

    "loading": "正在加载中请稍候...",
    "processing": "正在处理中...",
    "ready": "准备就绪可以使用",
    "available": "当前可用",
    "unavailable": "当前不可用",
    "busy": "正在忙碌中",
    "idle": "空闲中没在做事",
    "active": "处于活动状态",
    "inactive": "处于非活动状态",
    "online": "在线已连接", "offline": "离线未连接",
    "connected": "已连接成功", "disconnected": "连接已断开",

    "search": "输入关键字搜索内容",
    "filter": "按条件筛选，隐藏不符合的",
    "sort": "按指定顺序排列",
    "settings": "打开设置面板修改配置",
    "options": "可选配置项",
    "preferences": "个人偏好设置",
    "configuration": "项目或系统的配置",
    "profile": "用户配置方案或个人资料",
    "account": "用户账户信息",
    "login": "登录账户", "logout": "退出当前账户",
    "register": "注册新账户",
    "password": "输入密码",
    "username": "输入用户名",
    "email": "输入邮箱地址",
    "submit": "提交表单数据",
    "cancel": "取消当前操作返回",
    "confirm": "确认执行此操作",
    "reset": "恢复到默认设置",
    "refresh": "刷新页面内容",
    "restart": "重新启动程序",
    "shutdown": "关闭系统",
    "exit": "退出当前程序",
    "quit": "完全退出应用",

    "translate": "翻译文本到其他语言", "ocr": "识别图片中的文字",
    "clipboard": "系统剪贴板（Ctrl+C/Ctrl+V的内容）",
    "hotkey": "全局快捷键组合",
    "overlay": "浮在屏幕上方的半透明窗口",
    "opacity": "不透明度，越低越透明",
    "always on top": "窗口始终在最前面不被遮挡",
    "scan": "扫描识别当前画面中的文字",
    "capture": "截取屏幕区域",

    "color": "设置颜色", "background": "背景色/背景",
    "foreground": "前景色/文字颜色",
    "font": "字体样式和大小",
    "bold": "加粗字体", "italic": "斜体字体",
    "underline": "文字下方加下划线",
    "dark mode": "深色背景浅色文字",
    "light mode": "浅色背景深色文字",
    "theme": "整套视觉配色方案",

    "repository": "Git代码仓库",
    "branch": "独立的开发分支，互不影响",
    "checkout": "切换到指定分支或版本",
    "clone": "把远程仓库下载到本地",
    "fork": "把别人的仓库复制到自己的账号下",
    "staging": "暂存区，准备提交的文件列表",
    "diff": "展示两个版本之间的代码差异",
    "conflict": "代码合并冲突需要手动解决",
    "resolve": "解决冲突完成合并",

    "command": "在终端输入的执行指令",
    "terminal": "命令行终端窗口",
    "shell": "命令行解释器（cmd/powershell/bash）",
    "verbose": "输出详细的执行过程日志",
    "quiet": "不输出日志安静执行",
    "force": "强制执行跳过确认步骤",
    "dry run": "模拟执行看效果，不实际改动",

    "build": "编译打包生成可执行文件",
    "package": "打包成可分发的安装包",
    "dependencies": "项目依赖的第三方库列表",
    "onefile": "打包成单个exe文件",
    "executable": "可直接运行的可执行程序",
    "binary": "编译好的二进制机器码文件",

    "data": "数据集/数据源",
    "analysis": "数据分析和统计",
    "chart": "数据可视化图表",
    "report": "分析结果报告",
    "statistics": "数据统计汇总",
    "csv": "逗号分隔的表格数据文件",
    "excel": "Excel电子表格文件",
    "json": "JSON结构化数据格式",
    "xml": "XML标记语言数据格式",
    "parse": "解析文本提取结构化数据",
    "format": "指定数据的显示格式",
    "convert": "数据格式互相转换",

    "encrypt": "加密数据防止明文泄露",
    "decrypt": "解密还原加密的数据",
    "signature": "数字签名验证数据完整性",
    "verify": "验证签名或证书是否有效",
    "certificate": "SSL证书用于HTTPS加密",
    "ssl": "安全套接层加密协议",
    "tls": "传输层安全协议（SSL升级版）",
    "https": "加密的安全HTTP协议",

    "bypass": "绕过限制或检查",
    "permissions": "访问或操作的许可权限",
    "permission": "访问或操作的许可权限",
    "allow": "允许此操作", "deny": "拒绝此操作",
    "block": "阻止此请求", "access": "访问权限或进入",
    "grant": "授予权限", "revoke": "撤销已授予的权限",
    "restrict": "限制访问范围",
    "authenticate": "验证用户身份（确认你是谁）",
    "authorize": "检查是否有权限做这件事",

    "change": "修改/变更", "changes": "修改的内容/变更记录",
    "add": "添加新内容", "remove": "删除/移除",
    "edit": "编辑修改内容", "view": "查看内容（只读）",
    "preview": "预览最终效果", "detail": "查看详细信息",
    "start": "开始执行", "stop": "停止执行",
    "pause": "暂停执行", "resume": "从暂停处继续执行",
    "new": "新建", "old": "旧的",
    "fast": "快速模式", "slow": "慢速模式",
    "high": "高", "low": "低",
    "best": "最佳选项", "worst": "最差选项",
    "easy": "简单操作", "hard": "复杂操作",
    "simple": "简易模式", "complex": "复杂模式",
    "true": "成立/真", "false": "不成立/假",
    "check": "检查/勾选", "uncheck": "取消勾选",
    "name": "名称", "description": "描述说明",
    "title": "标题", "version": "版本号",
    "author": "作者", "date": "日期", "time": "时间",
    "default": "系统默认值", "custom": "自定义设置",
    "advanced": "高级选项", "basic": "基本设置",
    "current": "当前选中的", "back": "返回上一步",
    "home": "回到首页", "help": "打开帮助文档",
    "about": "查看版本和开发者信息",
    "license": "软件许可证条款",
    "terms": "使用条款和条件", "privacy": "隐私政策",
    "language": "界面显示语言", "region": "所在地区",
    "number": "数字/序号", "text": "文本内容",
    "image": "图片文件", "video": "视频文件",
    "audio": "音频文件", "link": "超链接地址",
    "code": "源代码", "script": "可执行的脚本",
    "module": "功能模块", "package": "可安装的软件包",
    "library": "第三方功能库", "framework": "开发框架",
    "plugin": "扩展功能的插件", "extension": "浏览器/IDE扩展",
    "driver": "硬件驱动程序",
    "process": "正在运行的程序进程",
    "thread": "进程内的执行线程",
    "task": "待完成的任务项",
    "event": "触发的事件通知",
    "handler": "处理事件的回调函数",
    "trigger": "触发条件满足时自动执行",
    "listener": "监听某个事件的发生",

    "the": "这个", "a": "一个", "an": "一个",
    "to": "去/到", "of": "的", "for": "给/为",
    "with": "用/带着", "from": "从/来自", "by": "通过/被",
    "in": "在...里", "on": "在...上", "at": "在...位置",
    "is": "是", "are": "是", "not": "不",
    "and": "和", "or": "或者", "but": "但是",
    "if": "如果", "then": "那么", "else": "否则",
    "this": "这个", "that": "那个",
    "all": "全部的", "any": "任意的",
    "only": "只有", "also": "同时也可以",
    "now": "现在", "before": "在...之前", "after": "在...之后",
    "first": "第一步", "last": "最后", "next": "下一步",
    "other": "其他的",
    "more": "查看更多", "less": "收起/更少",
    "already": "已经完成", "still": "仍然有效",
    "result": "执行结果", "content": "内容", "message": "消息提示",
}

PHRASES = {
    "machine learning": "机器学习（让计算机从数据中学习规律）",
    "deep learning": "深度学习（用多层神经网络处理复杂任务）",
    "artificial intelligence": "人工智能（AI，模拟人类智能的技术）",
    "open source": "开源（代码公开可自由使用修改）",
    "command line": "命令行界面（输入文字指令操作电脑）",
    "user interface": "用户界面（你看到和操作的界面）",
    "operating system": "操作系统（Windows/macOS/Linux等）",
    "source code": "源代码（程序员写的原始代码）",
    "version control": "版本控制（Git追踪代码历史变更）",
    "what you see is what you get": "所见即所得（编辑时看到的效果就是最终效果）",
    "split editor": "拆分编辑器（并排同时看两个文件）",
    "split right": "在右侧再开一个编辑窗口",
    "split down": "在下方再开一个编辑窗口",
    "move line up": "把这行代码往上移一行",
    "move line down": "把这行代码往下移一行",
    "go to line": "输入行号直接跳过去",
    "go to file": "输入文件名快速打开",
    "go to symbol": "在当前文件搜索函数/变量名",
    "stage all changes": "把所有已修改的文件加入Git暂存区准备提交",
    "stage all": "把所有修改的文件都加入暂存区",
    "find in files": "在整个项目文件夹中搜索内容",
    "replace in files": "整个项目中搜索并批量替换",
    "full screen": "全屏模式（最大化到填满屏幕）",
    "zen mode": "禅模式（极简界面，只剩编辑器，专注写代码）",
    "step over": "执行当前行但不进入函数内部",
    "step into": "进入当前行调用的函数里查看细节",
    "step out": "执行完当前函数并跳回调用处",
    "circuit breaker": "熔断机制（连续失败后暂停，防止系统崩溃）",
    "health check": "健康检查（确认服务是否正常运行中）",
}


def _fuzzy_correct(word, candidates, max_dist=1):
    if word in candidates:
        return word
    for c in sorted(candidates, key=len, reverse=True):
        if len(c) < 3:
            continue
        dist = _levenshtein(word, c)
        if dist <= max_dist:
            return c
    return word


def _levenshtein(a, b):
    if abs(len(a) - len(b)) > 2:
        return 999
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a):
        curr = [i + 1]
        for j, cb in enumerate(b):
            curr.append(min(
                prev[j + 1] + 1,
                curr[j] + 1,
                prev[j] + (0 if ca == cb else 1)
            ))
        prev = curr
        if min(prev) > 2:
            return 999
    return prev[-1]


def autocorrect(text, glossary_keys):
    import re
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text)
    corrected = {}
    for w in set(words):
        low = w.lower()
        if low in glossary_keys:
            continue
        fixed = _fuzzy_correct(low, glossary_keys, max_dist=1)
        if fixed != low:
            corrected[low] = fixed
    result = text
    for wrong, right in sorted(corrected.items(), key=lambda x: -len(x[0])):
        pattern = re.compile(r'\b' + re.escape(wrong) + r'\b', re.IGNORECASE)
        result = pattern.sub(right, result)
    return result


def lookup(text):
    import re
    text_lower = text.lower().strip()

    all_keys = set(GLOSSARY.keys()) | set(PHRASES.keys())
    text_lower = autocorrect(text_lower, all_keys)

    if text_lower in PHRASES:
        return PHRASES[text_lower]

    if text_lower in GLOSSARY:
        return GLOSSARY[text_lower]

    for phrase, trans in sorted(PHRASES.items(), key=lambda x: -len(x[0])):
        if phrase in text_lower:
            result = text_lower.replace(phrase, trans)
            for word, tword in sorted(GLOSSARY.items(), key=lambda x: -len(x[0])):
                pattern = re.compile(r'\b' + re.escape(word) + r'\b', re.IGNORECASE)
                result = pattern.sub(tword, result)
            result = re.sub(r'\s+', ' ', result).strip()
            return result

    result = text_lower
    replaced = False
    for word, tword in sorted(GLOSSARY.items(), key=lambda x: -len(x[0])):
        pattern = re.compile(r'\b' + re.escape(word) + r'\b', re.IGNORECASE)
        if pattern.search(result):
            result = pattern.sub(tword, result)
            replaced = True

    if replaced:
        result = re.sub(r'\s+', ' ', result).strip()
        return result
    return None
