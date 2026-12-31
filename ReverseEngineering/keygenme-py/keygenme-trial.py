#============================================================================#
#============================ARCANE CALCULATOR===============================#
#============================================================================#

import hashlib
from cryptography.fernet import Fernet
import base64



# GLOBALS --v
arcane_loop_trial = True
jump_into_full = False
full_version_code = ""

username_trial = "RICHARDSON"
bUsername_trial = b"RICHARDSON"

key_part_static1_trial = "academy{1n_7h3_kk3y_of_"
key_part_dynamic1_trial = "xxxxxxxx"
key_part_static2_trial = "}"
key_full_template_trial = key_part_static1_trial + key_part_dynamic1_trial + key_part_static2_trial

star_db_trial = {
  "Alpha Centauri": 4.38,
  "Barnard's Star": 5.95,
  "Luhman 16": 6.57,
  "WISE 0855-0714": 7.17,
  "Wolf 359": 7.78,
  "Lalande 21185": 8.29,
  "UV Ceti": 8.58,
  "Sirius": 8.59,
  "Ross 154": 9.69,
  "Yin Sector CL-Y d127": 9.86,
  "Duamta": 9.88,
  "Ross 248": 10.37,
  "WISE 1506+7027": 10.52,
  "Epsilon Eridani": 10.52,
  "Lacaille 9352": 10.69,
  "Ross 128": 10.94,
  "EZ Aquarii": 11.10,
  "61 Cygni": 11.37,
  "Procyon": 11.41,
  "Struve 2398": 11.64,
  "Groombridge 34": 11.73,
  "Epsilon Indi": 11.80,
  "SPF-LF 1": 11.82,
  "Tau Ceti": 11.94,
  "YZ Ceti": 12.07,
  "WISE 0350-5658": 12.09,
  "Luyten's Star": 12.39,
  "Teegarden's Star": 12.43,
  "Kapteyn's Star": 12.76,
  "Talta": 12.83,
  "Lacaille 8760": 12.88
}


def intro_trial():
    print("\n===============================================\n\
Welcome to the Arcane Calculator, " + username_trial + "!\n")    
    print("This is the trial version of Arcane Calculator.")
    print("The full version may be purchased in person near\n\
the galactic center of the Milky Way galaxy. \n\
Available while supplies last!\n\
=====================================================\n\n")


def menu_trial():
    print("___Arcane Calculator___\n\n\
Menu:\n\
(a) Estimate Astral Projection Mana Burn\n\
(b) [LOCKED] Estimate Astral Slingshot Approach Vector\n\
(c) Enter License Key\n\
(d) Exit Arcane Calculator")

    choice = input("What would you like to do, "+ username_trial +" (a/b/c/d)? ")
    
    if not validate_choice(choice):
        print("\n\nInvalid choice!\n\n")
        return
    
    if choice == "a":
        estimate_burn()
    elif choice == "b":
        locked_estimate_vector()
    elif choice == "c":
        enter_license()
    elif choice == "d":
        global arcane_loop_trial
        arcane_loop_trial = False
        print("Bye!")
    else:
        print("That choice is not valid. Please enter a single, valid \
lowercase letter choice (a/b/c/d).")


def validate_choice(menu_choice):
    if menu_choice == "a" or \
       menu_choice == "b" or \
       menu_choice == "c" or \
       menu_choice == "d":
        return True
    else:
        return False


def estimate_burn():
  print("\n\nSOL is detected as your nearest star.")
  target_system = input("To which system do you want to travel? ")

  if target_system in star_db_trial:
      ly = star_db_trial[target_system]
      mana_cost_low = ly**2
      mana_cost_high = ly**3
      print("\n"+ target_system +" will cost between "+ str(mana_cost_low) \
+" and "+ str(mana_cost_high) +" stone(s) to project to\n\n")
  else:
      # TODO : could add option to list known stars
      print("\nStar not found.\n\n")


def locked_estimate_vector():
    print("\n\nYou must buy the full version of this software to use this \
feature!\n\n")


def enter_license():
    user_key = input("\nEnter your license key: ")
    user_key = user_key.strip()

    global bUsername_trial
    
    if check_key(user_key, bUsername_trial):
        decrypt_full_version(user_key)
    else:
        print("\nKey is NOT VALID. Check your data entry.\n\n")


def check_key(key, username_trial):

    global key_full_template_trial

    if len(key) != len(key_full_template_trial):
        return False
    else:
        # Check static base key part --v
        i = 0
        for c in key_part_static1_trial:
            if key[i] != c:
                return False

            i += 1

        # TODO : test performance on toolbox container
        # Check dynamic part --v
        if key[i] != hashlib.sha256(username_trial).hexdigest()[4]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[5]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[3]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[6]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[2]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[7]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[1]:
            return False
        else:
            i += 1

        if key[i] != hashlib.sha256(username_trial).hexdigest()[8]:
            return False



        return True


def decrypt_full_version(key_str):

    key_base64 = base64.b64encode(key_str.encode())
    f = Fernet(key_base64)

    try:
        with open("keygenme.py", "w") as fout:
          global full_version
          global full_version_code
          full_version_code = f.decrypt(full_version)
          fout.write(full_version_code.decode())
          global arcane_loop_trial
          arcane_loop_trial = False
          global jump_into_full
          jump_into_full = True
          print("\nFull version written to 'keygenme.py'.\n\n"+ \
                 "Exiting trial version...")
    except FileExistsError:
    	sys.stderr.write("Full version of keygenme NOT written to disk, "+ \
	                  "ERROR: 'keygenme.py' file already exists.\n\n"+ \
			  "ADVICE: If this existing file is not valid, "+ \
			  "you may try deleting it and entering the "+ \
			  "license key again. Good luck")

def ui_flow():
    intro_trial()
    while arcane_loop_trial:
        menu_trial()



# Encrypted blob of full version
full_version = \
b"""
gAAAAABrFK-O7aYdpmm-V-7wWtg8taxT8OeBc09eBp57wIf0ISPnA7yaAhk298CtAlSJSSZ6A4bYf_9Ch6___NwWnBs-NYen2qxOKlRs1ELCz-_-s2s0pI13ECrnQZDVTHW0GQeuNRSHkkBhvDSKKZPsMftyh9GqUC9cSD0Rbm2xVYaTTMs10PKxPzhwHkGbe2gbHfuDicYBXmllRu8EyivWxvAPOGHy2bFXLTAaNwxwoKH9K7-1mPIRvPG8cQKkqv1gYAcRsfeZsfpcnDRnO5TRejQHwW0C2Z2dl9In615Bd1K-Y90nsqWHijs9mqt9ga2Nk8uF9VdhvbNNkQNYR3i0r0WymDjs68eZmU3WA9UbiJKGLh2vcCAPlvWCULwDcGORzqigrmrgQmq_opg23lgKsUawLhC4ZJ3IEIw9pflmrhbWVQ38TwNJxX9FyBQaSzw6fONZodKdrhPFW22zIM8pIBYufog09q9i913ZjbM8HRP9xWLk1nmzJTekb3UVuJ99bb-M01daBKr3X3ntjonrD50saBVW8EXAwF0nihQPWCIJDIVo08h1gs4bWOG4pA8OWZXf9HzlaKJkVB8tBkWgRd2YbhwtnqaduOfF9h5cTU5_YYZDjf7h0pIMQaQGU14WES4n-F0UuqONvBUoyQjgv7uEG4_HJTSCooykvkwN2N4bXiZZO4PIdLk0F2HeLSLhtS8HMIFPun4KlCuW_76lYf-DLTvDBV8o1sfPCyW0TzTgQpb5QhZxNCavEQ_ROcvpT57ktscvkIJE7wS3-h9Xr6ZUelEVqpep0bHOj5plkjsC4m8a1RpyFSQZ4-tp3ylsEQgyUuMNEDTvuxE4vt2UNc0pt4is0hdVcQHE29h3IH1eHDrHKtuGG8iBwGpqiHSIoGKrWQURLu5HpTNy6LDvyreMyjCWX0ZF-9oR28cXID1FfIH-u_Vn7qS12HxDza95-zvoo0ZQE2tvvQrSYA5n7mB_AhiVp481v9B0FclVDWxkhpD-uouZ2-h3b9xUvbgyCRl3OyqZFD4XssvGy_kfgon0sgBBwnQ3RaJwhXHhSMV5xtyvdet4gECqX8cI4BFEmlWSB-d2bvW6ucqmrYgpVrgG_OsQgyLxAoBbIpubLvmbebMmcja_2I5RxisVrsreBZqRIep5vOiLgfkcP3rPo1GZUHrmP5x775oFbfkppkCJBql34uaRpq8pk60DsjLRO5mOINw6D1W0UAyMwtGkuUUG0ZlydzPPsVyO1EiDlbK8Blgebcs6FvfUz9dIH4xNu8rzF6aE4gFTD6v0VQRpxesLPQp31BgnVNvOPJYLZiIxltw9m9y17vdydFw6-Pbfg4BiAW63djqgU09zS3qnTQNuR9j__IsvzNBNQrz4h_K7IrO7hDfrH7T2hR6oVa4KaYcgUwAU2a0Xun0HsjpeqLhr-CiIEwRiTzpmdUocwcVQAKlEF0o1tTTBgW_oidxXr4J3mGMbnGtyL7aU3WQFd_6Veeka-51nf4mzei6x1qLlf5LLkFjPDS--Kj8Y6NC1JG4bipfWMkKcfZwo837kB0F9FBpim5dMjVRGG8mW5UmQvLP74QfUmPCmkuQLEwLYHNynidsb87UyqFj_v_Tdp196psYBIsb-Q5iuIozdTXwU8o53YGTKNitsSApOXrneMODeD17XT_tAjOtdLK2Esfw5XbNWq1K1QgCifChID5dCO_fT-oPXJDtiIKorcMqpKfjHI3mrsc-0pSYErt5EHHBRKSdaCQdnoD9SfXJlFGBCC0Sn26YYwsiXGCVpYNrrZau69HCol90L612cSkcOc_I0ARFvjqOVWMFscMi4NwKV6KFh882VoUWBqjSETrNBxQaj97rJP46rGH5wiG01O9YY9bhubyFTd_lr7DU3nHD9OOMfl1sS6t2iu_MRgbm82g1cbrBKvhRoA2lhkuMnWfw5MifrGihBvXaVv2yF3rFVKWs3rw4trkljX8Dws3bRCYX3ff3gKfrkx7LzYDBViMiAjiVk8qycY12TEcdW3gcjkV4LUFXZpJ9R7BuK8nppRc0sbev8t_2iU8LLVSurjRq6zXUK_8Dge0U8tNdSmfMbAlpvvFDY5JS7K4gUW7A9h4FLrZUX8-VhOSvSA6PSuAufB-dUue73gz9c5qmIHLZFHhEUQinuhC4ZN6wt_DTMtpDiYMJe28PytlY39TRPYfpPk8M0gJwpIF55JSBBGJ_8g2TE9yPeo_-4j1ixdLQzymWBZcP9m0AYEp5Ob18jugwMBPyF-Lz2YU0Rr9EnHxxGAHriaHwPPgVWYoXu_iD3G5F0fqqsI12hscfkIDUz1jm_vyW73sT2li-W-V0JYZeVuHdOpz2kvc3kINu_JHMLQt9oGyC_Dg-Ko0QLMByEsPztgAxM8oj_usXQALF8TGJey5FGfz4C9nW-mC7rYYBd1iESXQXWJ0ZyjN5aMrZ47klGyXY-4oBayNFPQ6U0cwT0kPa9hNZcf3h844cQLLrTQH_XeZ062ywm7M9UrGlq9ChET8-O9WFJOmxlsRA8QzP-Q9WCAJsFVupMWOHsmiDLQQbG2XMI6R9LmAdPgRAH-Xhmodtr9pbVhe2sPccwOAEsb5Cxb2fzRGkIQ6gpSMPKDzHjYOH-3vUwPa-8nw52RV41QiXrBk1vwo7NaA6beHqqkmGBZYtxIdgLQKH764qFGHbdsJ3SpzGZUxMW8cJAxg6QySMWZW-y89PvzxKjGFgVBV4mfaDEcOs_EJKjBvjJQXigwuoq47zfzZPvb7v_M1vHB2T4EqWNUjhkK0dlae-MZ9bVM1Qlv6RJgJ58Ad5np01tzuh7j21_Gy9SleJR_9O5xVNNWghjSwCK39K6UzL3P3B5tnmq_gOmx9OHdXFEI7lb1QsrPQM_NNh_Cr4dsDVjrqUW5QGuxRWaeYG2xcC2hnCWM_Y8WPbs-h_vPqSnhCtFSn2Nrsf1litplvOV-sgRiXng9xaZClIQb-rXGSCZDX86i3W6oLQsb7RpY83RJZgRBAf78pCCCMvSKY5k8ZErdPlDiZ9SwY-SEGaJgfB6b5zrVd_u8eujH3tBL9ToCJqiiGEuarHLrY2bvem8f6lSleT9OsvSXxwcr8_bz-EwSr_2_dYFdRZd2lR9-1qWyfUNV6z86dFqaE3P7ez1-XJm1edRkbfZW990SO-jQqFcSnO2OxaSlmopVkzFbvf7qAefj5cDdx26MAXX7U3ETC71wyWk8gWNXP4OGUXiJvbWx6r_rus8uptJdtnTMnz3ph4hpcB8OskMYxwuue8QgGmy_cia-KuDjyAXppQIj-oW17YZtMaUsznWOCbSqVxFdYxKu_gbsIrn75BjG1wM0wE8T5ww__qlAIR-xDaW2s7vsJJpe6yn6minXC09iBIbkJ0Em7gmELhNB3hSOotWUZrTiGKFhWxTVxI8wJsiqCOQsC2GrLEOVhMsW1Ddi_ND-rgOXgYpaPa8aQvaBf0hYeyYFOSvqVE7E58rL7SMLP7X-_OC_qFuFRZU7rwtl49lct5CZfRfRIgdtk203780Ib0iOGuFcSiHjgwS3f9SBKU1AhoBUltzv6TV_kjSq0cYd3IKWBL700XiKqf-Wnyf0W3lPIppjKIt0G0_P6W7iB1CsH2Y9GqkWxeJ9Mj_x-PjVY7K1_q5SfCjuzRsxxCvV7yTFVoqgqWWxVFMFoIfCJstnM3RSo-gv0xcfdiDv5yfRe7uFgLWfqb7cEx3CRCWn1sPDSHlRGh9ITo1_7h--KaSGVmpIu_MDIgFunmbjeDp23OBy6UIZFdKPkD4nnBtzd1SvEjM_wRUMIwRZFRyt9JRehhfzjCkdAUmuy55R-Ls79lMQLAteQdOtXQEpqOjf77QR7_SvA==
"""



# Enter main loop
ui_flow()

if jump_into_full:
    exec(full_version_code)
