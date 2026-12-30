'use client'

import styles from './page.module.css'
import { useState, useEffect } from 'react'
import { useImmer } from 'use-immer';
import { useRouter } from 'next/navigation'
import { user_register, getInitialUser, emailF, codeF, stepBack } from '@/app/lib/actions';

export default function Page() {
    const [name, setName] = useState("")
    const [email, setEmail] = useState("")
    const [code, setCode] = useState("")
    const [password, setPassword] = useState("")
    const [file, setFile] = useState(null);
    const [step, setStep] = useState(1)
    const [messageError, setMessageError] = useState(null)
    const [isMounted, setIsMounted] = useState(false);
    const [preview, setPreview] = useState(null);
    const [buttonLoading, setButtonLoading] = useState(null)
    const [dataUser, setDataUser] = useImmer({ id: "", name: "", email: "", created: "", avatar: "" });

    const router = useRouter()



    useEffect(() => {
        if (dataUser.id) {
            localStorage.setItem("user_session", JSON.stringify(dataUser));
            }
        }, [dataUser]);


    const handleFileChange = (event) => {
        const selectedFile = event.target.files[0];
        if (selectedFile) {
            setFile(selectedFile); // Зберігаємо сам файл для відправки
            const objectUrl = URL.createObjectURL(selectedFile); // Створюємо тимчасовий URL
            setPreview(objectUrl); // Зберігаємо URL для показу
        }
    };

    const handleEmailF = async (event) => {
        event.preventDefault();
        setButtonLoading("...зачекайте")

        const response = await emailF(email);

        if (response.status == 200) {
            console.log("Ваш код підтвердження відправлено")
            setMessageError(null)
            setButtonLoading(null)
            setStep(step => step + 1)
        }
        if (response.status == 400) {
            setMessageError("Електрона пошта вже використовується")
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
    }
    
    const handleRegister = async (event) => {
        event.preventDefault();
        setButtonLoading("...зачекайте")
        const userData = {
            name: name,
            email: email,
            password: password,
            avatar: file,
        }
        const response = await user_register(userData)
        if (response.status == 200) {
            setDataUser(response.data)
            router.push("/profile")
            setButtonLoading(null)
            setStep(step => step + 1)
            return response
        }
    }

    const handleBack = async (event) => {
            event.preventDefault();
            if (step === 1) {
                router.push("/profile")
            }
            if (step === 2) {
                const response = await stepBack(email)
                if (response.status == 200) {
                    setMessageError(null)
                    setStep(step => step - 1)
                }
            }
            if (step === 3) {
                const response = await stepBack(email)
                if (response.status == 200) {
                    setMessageError(null)
                    setStep(step => step - 2)
                }
            }
        }

        useEffect(() => {
            setIsMounted(true)
            const user = getInitialUser()
            setDataUser(user)
            return () => {
                if (preview) {
                    URL.revokeObjectURL(preview);
                }
            }
        }, [])

        if (!isMounted) { return <div className={styles.loading}><p className={styles.loadingP}>...Завантаження сторінки</p></div>}

    return (
        <>
        <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@100..900&display=swap" rel="stylesheet"></link>
        {!dataUser.name ? (
        <>
        <div className={styles.screen}>
                <button onClick={handleBack} className={styles.buttonBack}><img src="/back.WebP" className={styles.backImg}/></button>
                {/* <p className={styles.welcomeTextP}>Зареєструйтеся щоб користуватися всіма можливостями StartHub</p> */}
            
            {step == 1 && (
                <div className={styles.basis}>
                    <div className={styles.imgContainer}>
                        <img src="/email.WebP" className={styles.img}/>
                    </div>
                    <p className={styles.error}>{messageError}</p>
                    <p className={styles.explanatoryText}>Ваша електрона пошта для реєстрації акаунту</p>
                    <form onSubmit={handleEmailF} className={styles.form}>
                        <input type="email" value={email} onChange={(event) => setEmail(event.target.value)} placeholder="Ваша електрона пошта" className={styles.input}></input>
                        <button className={styles.button} type="submit">{ buttonLoading ? (buttonLoading) : ("Далі") }</button>
                    </form>
                </div>
            )}

            {step == 2 && (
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

            {step == 3 && (
                <div className={styles.basis}>
                    <div className={styles.imgContainerPassword}>
                        <img src="/password.WebP" className={styles.img}/>
                    </div>
                    {messageError && <p className={styles.error}>{messageError}</p>}
                    <form onSubmit={handleRegister} className={styles.form}>
                        <div className={`${styles.inputFileDiv} ${preview ? styles.fileChosen : ''}`}>
                            {preview ? (
                                <img src={preview} alt="Avatar Preview" className={styles.avatarPreview} />
                            ) : (
                                <span className={styles.plusIcon}>+</span>
                            )}
                            <input 
                                type="file" 
                                onChange={handleFileChange}
                                className={styles.inputFile} 
                                accept="image/*"
                            />
                        </div>
                        {/* <p className={styles.explanatoryText}>Нік</p> */}
                        <input type="text" required value={name} onChange={(event) => setName(event.target.value)} placeholder="Ім'я" className={styles.inputStepThree}></input>
                        <p className={styles.contentWarning}>{ (name.length > 32) ? ("Максимальна кількість символів 32") : (null) }</p>
                        {/* <p className={styles.explanatoryText}>Пароль</p> */}
                        <input type="password" required value={password} onChange={(event) => setPassword(event.target.value)} placeholder="Пароль" className={styles.inputStepThree}></input>
                        <p className={styles.contentWarning}>{ (password.length < 8) ? ("Мінімальна кількість символів 8") : (null) }</p>
                        <button className={styles.button} type="submit">{ buttonLoading ? (buttonLoading) : ("Зареєструватися") }</button>
                    </form>
                </div>
            )}
            
        </div>
        </>
        ) : (<>
        <div className={styles.loading}>
            <p className={styles.loadingP}>Ви уже в акаунті</p>

        </div>
        </>)}
        </>
    )
}