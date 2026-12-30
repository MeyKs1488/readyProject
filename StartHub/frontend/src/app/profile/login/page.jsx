'use client'

import styles from './page.module.css'
import { useState, useEffect } from 'react'
import { useImmer } from 'use-immer'
import { useRouter } from 'next/navigation'
import { getInitialUser, stepBack, user_login, emailFLogin, codeF } from "@/app/lib/actions";

export default function Page() {
    const [isMounted, setIsMounted] = useState(false);
    const [dataUser, setDataUser] = useImmer({ id: "", name: "", email: "", created: "", avatar: "" });
    const [email, setEmail] = useState("");
    const [password, setPassword] = useState("");
    const [code, setCode] = useState("")
    const [step, setStep] = useState(1)
    const [messageError, setMessageError] = useState(null)
    const [buttonLoading, setButtonLoading] = useState(null)
    const router = useRouter()

    useEffect(() => {
        if (dataUser.id) {
            localStorage.setItem("user_session", JSON.stringify(dataUser));
            }
        }, [dataUser]);

    const handleEmailF = async (event) => {
        event.preventDefault();
        setButtonLoading("...зачекайте")

        const response = await emailFLogin(email);

        if (response.status == 200) {
            setMessageError(null)
            setButtonLoading(null)
            setStep(step => step + 1)
        }
        if (response.status == 400) {
            setMessageError("Електрона пошта не знайдена")
            setButtonLoading(null)
        }
        if (response.status == 401) {
            setMessageError("Вкажіть електрону пошту")
            setButtonLoading(null)
        }
    }

    const handleCodeF = async (event) => {
        event.preventDefault();
        setButtonLoading("...зачекайте")
        const data = {
            email: email,
            confirmation_code: code
        }
        const response = await codeF(data)
        if (response.status == 200) {
            setMessageError(null)
            setButtonLoading(null)
            setStep(step => step + 1)
        }
        if (response.status == 400) {
            setMessageError("Код невірний")
            setButtonLoading(null)
        }
        if (response.status == 401) {
            setMessageError("Вкажіть код")
            setButtonLoading(null)
        }
    }

    const handleLogin = async (event) => {
        event.preventDefault();
        setButtonLoading("...зачекайте")
        const userData = { email, password }
        const response = await user_login(userData);

        if (response.status == 200) {
            setMessageError(null)
            setButtonLoading(null)
            setDataUser(response.data);
            router.push('/profile')
            return response.data
        }
        if (response.status == 400) {
            setMessageError("Невірний пароль")
            setButtonLoading(null)
        }
    };

    const handleBack = async (event) => {
        event.preventDefault();
        if (step === 1) {
                router.push("/profile")
            }
        if (step === 2) {
            const response = await stepBack(email)
            if (response.status == 200) {
                setMessageError(null)
                setButtonLoading(null)
                setStep(step => step - 1)
            }
        }
        if (step === 3) {
            const response = await stepBack(email)
            if (response.status == 200) {
                setButtonLoading(null)
                setMessageError(null)
                setStep(step => step - 2)
            }
        }
    }

        useEffect(() => {
            setIsMounted(true)
            const user = getInitialUser()
            setDataUser(user)
        }, [])

        if (!isMounted) {return <div className={styles.loading}><p className={styles.loadingP}>...Завантаження сторінки</p></div>}

        return (
            <>
            <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap" rel="stylesheet"></link>
            {!dataUser.name ? (
            <>
            <div className={styles.screen}> 
                <div className={styles.buttonBack}>
                    <button onClick={handleBack} className={styles.buttonBack}><img src="/back.WebP" className={styles.backImg}/></button>
                </div>
                {/* <p className={styles.welcomeText}>Увійти в акаунт</p> */}
            { step == 1 && (
                <div className={styles.basis}>
                    <div className={styles.imgContainer}>
                        <img src="/email.WebP" className={styles.img}/>
                    </div>
                    <p className={styles.error}>{messageError}</p>
                    <p className={styles.explanatoryText}>Ваша електрона пошта для входу в акаунту</p>
                    <form onSubmit={handleEmailF} className={styles.form}>
                        <input type="email" value={email} onChange={(event) => setEmail(event.target.value)} placeholder="Ваша електрона пошта" className={styles.input}></input>
                        <button className={styles.button} type="submit">{ buttonLoading ? (buttonLoading) : ("Далі") }</button>
                    </form>
                </div>
            )}

            { step == 2 && (
                <div className={styles.basis}>
                    <div className={styles.imgContainer}>
                        <img src="/message.WebP" className={styles.img}/>
                    </div>
                    <p className={styles.error}>{messageError}</p>
                    <p className={styles.explanatoryText}>На <span className={styles.emailInside}>{email}</span> було надіслано 6-значний код підтвердження</p>
                    <p className={styles.explanatoryText}>Перевірте коду наявність та підтвердіть його</p>
                    <form onSubmit={handleCodeF} className={styles.form}>
                        <input placeholder="Код підтвердження" onChange={(event) => setCode(event.target.value)} value={code} className={styles.input}></input>
                        <button className={styles.button} type="submit">{ buttonLoading ? (buttonLoading) : ("Підтвердити") }</button>
                    </form>
                </div>
            )}

            { step == 3 && (
                <div className={styles.basis}>
                    <div className={styles.imgContainerPassword}>
                        <img src="/password.WebP" className={styles.img}/>
                    </div>
                    <p className={styles.error}>{messageError}</p>
                    <p className={styles.explanatoryText}>Пароль акаунту</p>
                    <form onSubmit={handleLogin} className={styles.form}>
                        <input type="email" value={email} readOnly className={styles.input}/>
                        <input type="text" value={password} onChange={(event) => setPassword(event.target.value)} className={styles.input} placeholder="Пароль"/>
                        <button type="submit" className={styles.button}>Увійти</button>
                    </form>
                </div>
            )}
            </div>
            </>
            ) : (<>
            <div className={styles.loading}><p className={styles.loadingP}>Ви уже в акаунті</p>
            </div>
            </>)}
            </>
        );
    }