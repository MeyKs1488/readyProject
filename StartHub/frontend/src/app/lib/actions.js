import axios from "axios";

// http://127.0.0.1:8000 замість http://127.0.0.1:8000 через npx localtunnel --port 8000


    export const getInitialUser = () => {
        if (typeof window !== "undefined") {
            const saved = localStorage.getItem("user_session");
            return saved ? JSON.parse(saved) : { id: "", name: "", email: "", created: "", avatar: "" };
        }
        return { id: "", name: "", email: "", created: "", avatar: "" };
};
    // const [name, setName] = useState("");
    // const [email, setEmail] = useState("");
    // const [login, setLogin] = useState("");
    // const [password, setPassword] = useState("");

    export const user_register = async (userData) => {
        try {
            // const response = await axios.post("http://127.0.0.1:8000/user/register/", userData, {
            //     headers: {
            //         'Content-Type': 'multipart/form-data' // Цей заголовок КАЖЕ серверу: "Чекай на файл!"
            //     }
            // })
            // return response

            const response = await axios.post("http://127.0.0.1:8000/user/register/", userData)
            return response


        } catch (error) {
            if (error.response.status == 401) {
                console.log("Електрона пошта вже була використана")
            } else if (error.response.status == 400) {
                console.log("Не валідні дані")
            }
        }
    }

    // export const detailData = async (id) => {
    //     try {
    //         const response = await axios.get("", id)
    //         return response.data
    //     } catch {
    //         return ({
                
    //         })
    //     }
    // }

    export const emailF = async (email) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/user/email/", {email: email})
            return {
                data: response.data,
                status: response.status,
            }
        } catch (error) {
            if (error.response) {
            if (error.response.status === 400) {
                console.log("Помилка 400: пошта вже зайнята");
            }
            return { error: "Server error", status: error.response.status };
        } else if (error.request) {
            // Запит був зроблений, але відповіді немає (ERR_CONNECTION_REFUSED тут)
            console.error("Сервер спить або вимкнений. Перевір Django!");
            return { error: "No response from server" };
        } else {
            console.error("Помилка налаштування запиту:", error.message);
            return { error: error.message };
        }
        }
    }

    export const emailFLogin = async (email) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/user/email/login/", {email: email})
            return {
                data: response.data,
                status: response.status,
            }
        } catch (error) {
            if (error.response) {
            if (error.response.status === 400) {
                console.log("Помилка 400: пошта не використовується");
            }
            return { error: "Server error", status: error.response.status };
        } else if (error.request) {
            console.error("Сервер спить або вимкнений. Перевір Django!");
            return { error: "No response from server" };
        } else {
            console.error("Помилка налаштування запиту:", error.message);
            return { error: error.message };
        }
        }
    }

    export const codeF = async ({ email, confirmation_code  }) => {
        const data = {
            email: email,
            confirmation_code: confirmation_code
        }
        // або 
        // const data = {
        //     email,
        //     confirmation_code
        // }
        try {
            const response = await axios.post("http://127.0.0.1:8000/user/code/", data)
            return response
        } catch (error) {
            if (error.response.status == 400) {
                return error.response
            }
            if (error.response.status == 401) {
                return error.response
            }
        }   
    }


    export const stepBack = async ({ email }) => {
            const response = await axios.post("http://127.0.0.1:8000/back/", email)
            return response
    }

    export const user_login = async (userData) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/user/login/", userData)
                localStorage.setItem("user_session", JSON.stringify(response.data))
                return response
        } catch (error) {
            console.log("Не правильні дані входу")
            return error.response
        }
    }

    export const user_exit = async (event) => {
        event.preventDefault();
        try {
            if ( typeof window !== "undefined") {
                localStorage.removeItem("user_session")
                setDataUser({id: "", name: "", email: "", created: ""})
            }
        } catch {
            console.log("Ви не увійшли в акаунт щоб виходити з нього")
        }
    }



    export const postCreate = async (data_post) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/post/created/", data_post)
            return response
        } catch (error) {
            console.log("Дані не відповідають вимогам " + error.response.status)
            return error.response
        }
    }

    export const categoryList = async () => {
        try {
        const response = await axios.get("http://127.0.0.1:8000/category/")
        return response
    } catch (error) {
        console.error("Помилка сервера:", error);
        return error.response
    }
        
    }

    export const subCategoryList = async (category) => {
        try {
        // const fff = `http://127.0.0.1:8000/sub_category/${categoryId}/`
        // console.log(fff)
        const response = await axios.get(`http://127.0.0.1:8000/sub_category/${category}/`)
        return response
    } catch (error) {
        console.error("Помилка сервера:", error);
        return error.response
    }
}

    export const statusList = async () => {
        try {
            const response = await axios.get("http://127.0.0.1:8000/status/")
            return response
        } catch (error) {
        console.error("Помилка сервера:", error);
        return error.response
    }
    }

    export const post_delete = async (event, post_id) => {
        event.preventDefault();
        try {
            const delete_post = {
                post: post_id
            }
            const response = await axios.delete(`http://127.0.0.1:8000/post/delete/`, delete_post)
            return response
        } catch (error) {
        console.error("Помилка сервера:", error);
        return error.response
    }
    }

    export const postCommentCreated = async (data_comment) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/post/comment/created/", data_comment)
            return response
        } catch (error) {
            return error.response
        }
    }

    export const post_comment_delete = async (comment_id) => {
        try {
            const delete_comment = {
                post: post_id,
                comment: comment_id
            }
            const response = await axios.delete(`http://127.0.0.1:8000/post/comment/delete/${comment_id}/`, delete_comment)
            
        } catch {

        }
    }


    export const userDetailData = async (user_id) => {
        try {
            const response = await axios.get(`http://127.0.0.1:8000/user/${user_id}/detail`)
            return response
        } catch (error) {
            console.error("Помилка сервера:", error);
            return error.response || { status: 500 };
        }
    }


    export const postInfo = async (post_id) => {
        try {
            const response = await axios.get(`http://127.0.0.1:8000/post/${post_id}`)
            return response
        } catch (error) {
            console.log("Помилка сервера postInfo: ", error)
            return error.response
        }
    }


//     <Link href={`/posts/${post.id}`}>
//   <h3>{post.title}</h3>
// </Link>


    export const anotherUser = async (user_id) => {
        try {
            const response = await axios.get(`http://127.0.0.1:8000/post/another/${user_id}`)
            return response
        } catch (error) {
            console.log("Помилка сервера anotherUser: ", error)
            return error.response
        }
    }

    export const postLikeAction = async (data) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/post/like/", data)
            return response
        } catch (error) {
            console.log("Помилка postLikeAction ", error)
            return error.response
        }
    }

    export const postSaveAction = async (data) => {
        try {
            const response = await axios.post("http://127.0.0.1:8000/post/save/", data)
            return response
        } catch (error) {
            console.log("Помилка postLikeAction ", error)
            return error.response
        }
    }

    export const pageHome = async () => {
        try {
            const response = await axios.get("http://127.0.0.1:8000/home/")
            return response
        } catch (error) {
            console.log("Помилка pageHome: ", error)
            return error.response
        }
    }

    export const userChange = async (formData) => {
        try {
            const response = await axios.patch("http://127.0.0.1:8000/user/change", formData)
            return response
        } catch (error) {
            return error.response
        }
    }