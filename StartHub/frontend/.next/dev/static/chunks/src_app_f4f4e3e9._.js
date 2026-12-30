(globalThis.TURBOPACK || (globalThis.TURBOPACK = [])).push([typeof document === "object" ? document.currentScript : undefined,
"[project]/src/app/profile/login/page.module.css [app-client] (css module)", ((__turbopack_context__) => {

__turbopack_context__.v({
});
}),
"[project]/src/app/lib/actions.js [app-client] (ecmascript)", ((__turbopack_context__) => {
"use strict";

__turbopack_context__.s([
    "getInitialUser",
    ()=>getInitialUser,
    "user_login",
    ()=>user_login,
    "user_register",
    ()=>user_register
]);
var __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__ = __turbopack_context__.i("[project]/node_modules/axios/lib/axios.js [app-client] (ecmascript)");
;
const getInitialUser = ()=>{
    if ("TURBOPACK compile-time truthy", 1) {
        const saved = localStorage.getItem("user_session");
        return saved ? JSON.parse(saved) : {
            id: "",
            name: "",
            email: "",
            created: ""
        };
    }
    //TURBOPACK unreachable
    ;
};
const user_register = async (event)=>{
    event.preventDefault();
    try {
        const userData = {
            name: name,
            email: email,
            login: login,
            password: password
        };
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].post("http://127.0.0.1:8000/user/register/", userData);
    } catch (error1) {
        if (error1.response.status == 401) {
            console.log("Електрона пошта вже була використана");
        } else if (error1.response.status == 400) {
            console.log("Не валідні дані");
        }
    }
};
const user_login = async (userData)=>{
    try {
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].post("http://127.0.0.1:8000/user/login/", userData);
        if (response.status == 200) {
            setDataUser(response.data);
            localStorage.setItem("user_session", JSON.stringify(response.data));
            return response;
        }
    } catch (error1) {
        console.log("Не правильні дані входу");
    }
};
const user_exit = async (event)=>{
    event.preventDefault();
    try {
        if ("TURBOPACK compile-time truthy", 1) {
            localStorage.removeItem("user_session");
            setDataUser({
                id: "",
                name: "",
                email: "",
                created: ""
            });
        }
    } catch  {
        console.log("Ви не увійшли в акаунт щоб виходити з нього");
    }
};
const post_create = async (event)=>{
    event.preventDefault();
    try {
        const post_data = {
            user: dataUser,
            user_id: dataUser.id,
            user_name: dataUser.name,
            title: title,
            content: content,
            category: category,
            subcategory: subcategory,
            status_post: status_post,
            likes_count: likes_count,
            comments_count: comments_count,
            created: created
        };
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].post("http://127.0.0.1:8000/post/created/", post_data);
    } catch  {
        console.log("Дані не відповідають вимогам " + error.response.status);
    }
};
const post_delete = async (event, post_id1)=>{
    event.preventDefault();
    try {
        const delete_post = {
            post: post_id1
        };
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].delete(`http://127.0.0.1:8000/post/delete/${post_id1}`, delete_post);
    } catch  {}
};
const post_change = async (event, post_id1)=>{
    event.preventDefault();
    const post_data_change = {
        post_id: post_id1,
        user_id: dataUser.id,
        title: title,
        content: content,
        category: category,
        subcategory: subcategory,
        status_post: status_post
    };
    try {
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].patch(`http://127.0.0.1:8000/post/change/`, post_data_change);
    } catch  {
        console.log("Дані не відповідають вимогам " + error.response.status);
    }
};
const post_comment = async (event, post_id1)=>{
    try {
        const data_comment = {
            user_name: user_name,
            user: user_id,
            post: post_id1,
            text: text
        };
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].post("http://127.0.0.1:8000/post/comment/", data_comment);
        console.log("Успіх! Сервер повернув:", response.data);
    } catch  {
        console.log("Не валідні дані коментаря");
    }
};
const post_comment_delete = async (event, comment_id)=>{
    try {
        const delete_comment = {
            post: post_id,
            comment: comment_id
        };
        const response = await __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$axios$2f$lib$2f$axios$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["default"].delete(`http://127.0.0.1:8000/post/comment/delete/${comment_id}`, delete_comment);
    } catch  {}
};
if (typeof globalThis.$RefreshHelpers$ === 'object' && globalThis.$RefreshHelpers !== null) {
    __turbopack_context__.k.registerExports(__turbopack_context__.m, globalThis.$RefreshHelpers$);
}
}),
"[project]/src/app/profile/login/page.js [app-client] (ecmascript)", ((__turbopack_context__) => {
"use strict";

__turbopack_context__.s([
    "default",
    ()=>Page
]);
var __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__ = __turbopack_context__.i("[project]/node_modules/next/dist/compiled/react/jsx-dev-runtime.js [app-client] (ecmascript)");
var __TURBOPACK__imported__module__$5b$project$5d2f$src$2f$app$2f$profile$2f$login$2f$page$2e$module$2e$css__$5b$app$2d$client$5d$__$28$css__module$29$__ = __turbopack_context__.i("[project]/src/app/profile/login/page.module.css [app-client] (css module)");
var __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$index$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__ = __turbopack_context__.i("[project]/node_modules/next/dist/compiled/react/index.js [app-client] (ecmascript)");
var __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$use$2d$immer$2f$dist$2f$use$2d$immer$2e$module$2e$mjs__$5b$app$2d$client$5d$__$28$ecmascript$29$__ = __turbopack_context__.i("[project]/node_modules/use-immer/dist/use-immer.module.mjs [app-client] (ecmascript)");
var __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$navigation$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__ = __turbopack_context__.i("[project]/node_modules/next/navigation.js [app-client] (ecmascript)");
var __TURBOPACK__imported__module__$5b$project$5d2f$src$2f$app$2f$lib$2f$actions$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__ = __turbopack_context__.i("[project]/src/app/lib/actions.js [app-client] (ecmascript)");
;
var _s = __turbopack_context__.k.signature();
'use client';
;
;
;
;
;
function Page() {
    _s();
    const [dataUser, setDataUser] = (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$use$2d$immer$2f$dist$2f$use$2d$immer$2e$module$2e$mjs__$5b$app$2d$client$5d$__$28$ecmascript$29$__["useImmer"])((0, __TURBOPACK__imported__module__$5b$project$5d2f$src$2f$app$2f$lib$2f$actions$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["getInitialUser"])());
    const [email, setEmail] = (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$index$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["useState"])("");
    const [login, setLogin] = (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$index$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["useState"])("");
    const [password, setPassword] = (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$index$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["useState"])("");
    (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$index$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["useEffect"])({
        "Page.useEffect": ()=>{
            if (dataUser.id) {
                localStorage.setItem("user_session", JSON.stringify(dataUser));
            }
        }
    }["Page.useEffect"], [
        dataUser
    ]);
    const handleLogin = async (event)=>{
        event.preventDefault();
        const formDetails = {
            email,
            login,
            password
        };
        const response = await (0, __TURBOPACK__imported__module__$5b$project$5d2f$src$2f$app$2f$lib$2f$actions$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["user_login"])(formDetails, setDataUser);
        if (response.status === 200) {
            localStorage.setItem("user_session", JSON.stringify(response.data));
            setDataUser(response.data);
        }
    };
    const inValidP = password.length > 8;
    const inValidL = login.length > 8;
    return /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])(__TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["Fragment"], {
        children: /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])("div", {
            children: /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])("form", {
                onSubmit: handleLogin,
                children: [
                    /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])("input", {
                        type: "email",
                        value: email,
                        placeholder: "Електрона пошта",
                        onChange: (event)=>setEmail(event.target.value),
                        style: {
                            border: email ? "2px solid green" : "2px solid red"
                        }
                    }, void 0, false, {
                        fileName: "[project]/src/app/profile/login/page.js",
                        lineNumber: 39,
                        columnNumber: 21
                    }, this),
                    /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])("input", {
                        type: "password",
                        value: password,
                        placeholder: "Пароль",
                        onChange: (event)=>setPassword(event.target.value),
                        style: {
                            border: inValidP ? "2px solid green" : "2px solid red"
                        }
                    }, void 0, false, {
                        fileName: "[project]/src/app/profile/login/page.js",
                        lineNumber: 40,
                        columnNumber: 21
                    }, this),
                    /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])("input", {
                        type: "text",
                        value: login,
                        placeholder: "Логін",
                        onChange: (event)=>setLogin(event.target.value),
                        style: {
                            border: inValidL ? "2px solid green" : "2px solid red"
                        }
                    }, void 0, false, {
                        fileName: "[project]/src/app/profile/login/page.js",
                        lineNumber: 41,
                        columnNumber: 21
                    }, this),
                    /*#__PURE__*/ (0, __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$next$2f$dist$2f$compiled$2f$react$2f$jsx$2d$dev$2d$runtime$2e$js__$5b$app$2d$client$5d$__$28$ecmascript$29$__["jsxDEV"])("button", {
                        type: "submit",
                        children: "Увійти"
                    }, void 0, false, {
                        fileName: "[project]/src/app/profile/login/page.js",
                        lineNumber: 42,
                        columnNumber: 21
                    }, this)
                ]
            }, void 0, true, {
                fileName: "[project]/src/app/profile/login/page.js",
                lineNumber: 38,
                columnNumber: 17
            }, this)
        }, void 0, false, {
            fileName: "[project]/src/app/profile/login/page.js",
            lineNumber: 37,
            columnNumber: 13
        }, this)
    }, void 0, false);
}
_s(Page, "BzDrdE/GLa9hbdA5GAbXSwAmvDU=", false, function() {
    return [
        __TURBOPACK__imported__module__$5b$project$5d2f$node_modules$2f$use$2d$immer$2f$dist$2f$use$2d$immer$2e$module$2e$mjs__$5b$app$2d$client$5d$__$28$ecmascript$29$__["useImmer"]
    ];
});
_c = Page;
var _c;
__turbopack_context__.k.register(_c, "Page");
if (typeof globalThis.$RefreshHelpers$ === 'object' && globalThis.$RefreshHelpers !== null) {
    __turbopack_context__.k.registerExports(__turbopack_context__.m, globalThis.$RefreshHelpers$);
}
}),
]);

//# sourceMappingURL=src_app_f4f4e3e9._.js.map