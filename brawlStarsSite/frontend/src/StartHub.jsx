import { useState, useEffect } from "react";
import { useImmer } from "use-immer";
import axios from "axios";

export function StartHub() {
    const [dataUser, setDataUser] = useImmer({
        id: "",
        name: "",
        email: "",
        created: "",
    })
    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [login, setLogin] = useState("");
    const [password, setPassword] = useState("");

    const user_register = async (event) => {
        event.preventDefault()
        try {
            const userData = {
            name: name,
            email: email,
            login: login,
            password: password
        };
            const response = await axios.post("http://127.0.0.1:8000/user/register", userData)
            setddd(response)
        } catch (error) {
            if (error.response.status == 401) {
                console.log("Електрона пошта вже була використана")
            } else if (error.response.status == 400) {
                console.log("1Помилка сторінки. Код помилки: " + error)
            }
        }
    }



    const user_login = async (event) => {
        event.preventDefault();
        try {
            const userData = {
                email: email,
                login: login,
                password: password
        };
            const response = await axios.post("http://127.0.0.1:8000/user/login/", userData)
            if (response.status == 200) {
                setDataUser(draft => {
                    draft.id = response.data.id;
                    draft.name = response.data.name;
                    draft.email = response.data.email;
                    draft.created = response.data.created;
                });
            }
        } catch (error) {
            console.log("Помилка сторінки. Код помилки:fgg " + error)
        }
    }



    const post_create = async (event) => {
        event.preventDefault();
        try {
            const post_data = {
                user: dataUser,
                user_id: dataUser.id,
                user_name: dataUser.user_name,
                title: title,
                content: content,
                category: category,
                subcategory: subcategory,
                status_post: status_post,
                likes_count: likes_count,
                comments_count: comments_count,
                created: created
        };
            const response = await axios.post("http://127.0.0.1:8000/post/create", post_data)
        } catch {
            console.log("Помилка " + error.response.status)
        }
    }

    const post_change = async (event, post_id) => {
        event.preventDefault();
        const post_data_change = {
            user_id: dataUser.id,
            title: title,
            content: content,
            category: category,
            subcategory: subcategory,
            status_post: status_post,
        }
        try {
            const response = await axios.patch(`http://127.0.0.1:8000/post/change/${post_id}`, post_data_change)

        } catch {
            console.log("Помилка " + error.response.status)
        }
    }

    const post_coment = async (event, post_id) => {
        try {
            data_comment = {
                comment_id: id,
                user_name: user_name,
                user_id: user_id,
                post_id: post_id,
            }
            const response = await axios.post("http://127.0.0.1:8000/post/change/", data_comment)
        } catch {
            
        }
    }

    return (
        <>
        <form onSubmit={user_login}>
            <input type="email" value={email} onChange={(e) => setEmail(e.target.value)}/>
            <input type="text" value={login} onChange={(e) => setLogin(e.target.value)}/>
            <input type="text" value={password} onChange={(e) => setPassword(e.target.value)}/>
            <button type="submit">Надіслати</button>
        </form>
        </>
    )
}