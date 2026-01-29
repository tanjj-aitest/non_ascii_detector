/******************************[ START PGM HEADER ]***************************************
*
* Program Name            : _detect_NON-ASCII_chars_esub.sas
* Program Purpose         : Detect non-ASCII characters in all files within e-sub package, export the detections into excel
*
* Compound/Study/Analysis : NA
* Program Author          : Jianjun TAN
* Date Completed          : 2025-01-20
*
* Input Datasets          : All files in esub folder
*
* Output Datasets         : Excel files with non-ASCII character detections
*
* macros called           : %xpt2loc
*
* Macros Programs         :
*
* System                  : SAS version 9.4 (PC Unicode, TS1M9)
* Revision History
* --------------------------------------------------------------------------------------
* Revision Date           :
* Revised by              :
* Revision Description    :
*******************************[ STOP PGM HEADER ]**************************************/
/* To clean library WORK */
proc delete data=work._all_;
run;

/*==================================================================*/
/* Initializations */
/*==================================================================*/
%let charsmeta=\32-\177; ***ASCII character, from Tables of Perl Regular Expression (PRX) Metacharacters, exclude the non-printable ASCII control characters(0-31);

/*==================================================================*/
/* Main Macros */
/*==================================================================*/

/*** Macro 1: Detect non-ASCII characters in XPT files (SAS datasets) ***/
%macro detect_dbchars_xpt(filepath=, fileid=);

/* Assign library and filerefs */
%let ds=;
%let libpath=;
%let filename=%sysfunc(scan(&filepath,-1,%str(\)));
%let libpath=%substr(&filepath,1,%length(&filepath)-%length(&filename));
%if %index(&filename,%str(.)) gt 0 %then %do;
    %let ds=%sysfunc(scan(&filename,1,%str(.)));
%end;

%if %sysfunc(exist(_xpt_err_&fileid)) %then %do;
    proc delete data=_xpt_err_&fileid;
    run;
%end;

/* Read xpt file into SAS dataset */

%put NOTE: >>> read &ds xpt file into SAS datasets. ;
libname _tmplib "&libpath";
%if %sysfunc(exist(_tmplib.&ds)) %then %do;
    %put WARNING: &ds already exists in &libpath.;
%end;
%else %do;
    filename xptfile "%sysfunc(pathname(_tmplib))/%lowcase(&ds).xpt";
    %xpt2loc(libref=_tmplib,memlist=&ds.,filespec=xptfile);
    filename xptfile clear;
%end;

/*dataset-level (Label of datasets)*/
proc sql;
    create table _ds_&fileid as
    select *
    from dictionary.tables
        where strip(upcase(libname))="_TMPLIB" and strip(upcase(memtype))="DATA" and strip(upcase(memname))="%upcase(&ds)"
    order by libname, memname;
quit;

/*variable-level (Label of variables)*/
proc sql;
    create table _vars_&fileid as
    select *
    from dictionary.columns
        where strip(upcase(libname))="_TMPLIB" and strip(upcase(memtype))="DATA" and strip(upcase(memname))="%upcase(&ds)"
    order by libname, memname, varnum;
quit;

/*non-ASCII characters in dataset-level/variable-level.*/
data _all_labels_&fileid;
    set _ds_&fileid(in=ds) _vars_&fileid(in=var);
    length filepath filedir $500. ErrLevel $10. value $20000. has_db $1. dbchars $20000.;
    filepath="&filepath";
    filedir="&libpath";
    if ds then do; ErrLevel='DSLABEL'; value=strip(memlabel); end;
    if var then do; ErrLevel='VARLABEL'; value=strip(label); end;
    has_db = ifc(klength(strip(value)) ne length(strip(value)), "Y", "N");
    initpos=prxmatch('/[^'||"&charsmeta"||']/', value);
    dbchars=prxchange('s/['||"&charsmeta"||']//', -1, value);
run;

/*Non-ASCII characters in value-level (values of character variables)*/
data _vars_char_&fileid;
    set _vars_&fileid;
    where strip(lowcase(type))='char';
run;
proc sort data=_vars_char_&fileid;
    by libname memname varnum;
run;

data _vars_value_&fileid;
    set _vars_char_&fileid;
    by libname memname varnum;
    length filepath filedir $500. ErrLevel $10. value $20000. has_db $1. initpos 8. dbchars $20000.;
    filepath="&filepath";
    filedir="&libpath";
    ErrLevel='VARVALUE';

    dsid=open(strip(libname)||"."||strip(memname),'i');
    if dsid >0 then do;
        var_num=varnum(dsid, strip(name));
        var_type = vartype(dsid, var_num);
        if var_type = "C" then do;
            row_count = 0;
            do while (fetch(dsid) = 0);
                row_count + 1; rowseq=row_count;
                value = strip(getvarc(dsid, var_num));
                has_db = ifc(klength(strip(value)) ne length(strip(value)), "Y", "N");
                initpos=prxmatch('/[^'||"&charsmeta"||']/', value);
                dbchars=prxchange('s/['||"&charsmeta"||']//', -1, value);
                if not missing(value) and has_db='Y' then output;
            end;
        end;
    end;

    rc=close(dsid);
    drop dsid rc var_num var_type row_count;
run;

data _xpt_err_&fileid;
    set _all_labels_&fileid(where=(has_db='Y')) _vars_value_&fileid;
    label filepath="File Path" ErrLevel="Error Level" value="Value" has_db="If non-ASCII?" dbchars="Specific Non-ASCII characters" initpos="1st position";
run;

proc sort data=_xpt_err_&fileid nodup;
    by _all_;
run;

/* Clear library */
%if %sysfunc(exist(_tmplib.&ds)) %then %do;
    proc delete data=_tmplib.&ds;
    run;
%end;
libname _tmplib clear;

proc delete data=_ds_&fileid _vars_&fileid _all_labels_&fileid _vars_char_&fileid _vars_value_&fileid;
run;

%mend detect_dbchars_xpt;

/*** Macro 2: Detect non-ASCII characters in text-based files (XML, TXT, XSL, etc.) ***/
%macro detect_dbchars_textfile(filepath=, fileid=);

/* Assign library and filerefs */
%let ds=;
%let libpath=;
%let filename=%sysfunc(scan(&filepath,-1,%str(\)));
%let libpath=%substr(&filepath,1,%length(&filepath)-%length(&filename));
%if %index(&filename,%str(.)) gt 0 %then %do;
    %let ds=%sysfunc(scan(&filename,1,%str(.)));
%end;

%if %sysfunc(exist(_file_strs_&fileid)) %then %do;
    proc delete data=_file_strs_&fileid;
    run;
%end;

/*Import text file into SAS as strings*/
filename fileref "&filepath";
data _file_strs_&fileid;
    length filepath $500.;
    filepath="&filepath";
    length filedir $500. filename $200. fileext $10.;
    if index(filepath,'.') gt 0 then do;
        filename = scan(filepath, -1, '\');
        fileext = lowcase(scan(filename, -1, '.'));
        filedir = substr(strip(filepath),1,length(strip(filepath))-length(strip(filename)));
    end;
    else do;
        call missing(filename,fileext);
        filedir=filepath;
    end;

    length strno 8. string $20000.;
    infile fileref truncover;
    input string $char20000.;
    strno=_n_;
run;
filename fileref clear;

/*Detect non-ASCII characters in strings*/
data _file_err_&fileid;
    set _file_strs_&fileid;
    length ErrLevel $10. value $20000. has_db $1. initpos 8. dbchars $20000.;
    ErrLevel='FILESTR';

    value = strip(string);
    has_db = ifc(klength(strip(value)) ne length(strip(value)), "Y", "N");
    initpos=prxmatch('/[^'||"&charsmeta"||']/', value);
    dbchars=prxchange('s/['||"&charsmeta"||']//', -1, value);
    if not missing(value) and has_db='Y' then output;

    keep filepath filename strno value has_db dbchars initpos;
    label filepath="File Path" filename="File Name" strno="Line Number" ErrLevel="Error Level"
          value="Value" has_db="If non-ASCII?" dbchars="Specific Non-ASCII characters" initpos="1st position";
run;

proc sort data=_file_err_&fileid nodupkey;
    by filepath strno value;
run;

/*%if %sysfunc(exist(_file_strs_&fileid)) %then %do;*/
/*    proc delete data=_file_strs_&fileid;*/
/*    run;*/
/*%end;*/

%mend detect_dbchars_textfile;


/*** Macro 3: Scan directory and process all files ***/
%macro scan_and_detect(dirpath=, export2xlsx=N, outpath=);

/* Get list of all files in directory and subdirectories */
filename dirlist pipe "dir ""&dirpath"" /s /b";

data _all_files;
    length filepath $500.;
    infile dirlist truncover;
    input filepath $char500.;

    /* Extract file information */
    length filedir $500. filename $200. fileext $10.;
    if index(filepath,'.') gt 0 then do;
        filename = scan(filepath, -1, '\');
        fileext = lowcase(scan(filename, -1, '.'));
        filedir = substr(strip(filepath),1,length(strip(filepath))-length(strip(filename)));
    end;
    else do;
        call missing(filename,fileext);
        filedir=filepath;
    end;

    /* Filter for relevant file types */
    if not missing(fileext) and index(filename , 'ESUB_dbchars.xlsx') le 0;

run;
proc sort data=_all_files;
    by filepath;
run;

filename dirlist clear;

/* Process each folder and each file type */
data _all_files;
    set _all_files end=eof;

    length errds $200.;
    *** For XPT files, group by directory and create library;
    if fileext = 'xpt' then do;
        call execute('%nrstr(%detect_dbchars_xpt(filepath='||strip(filepath)||', fileid='||strip(put(_n_, best.))||'))');
        errds="_xpt_err_"||strip(put(_n_, best.));
    end;
    *** For text-based files (XML, TXT, XSL), process individually;
    else if fileext in ('xml', 'txt', 'xsl') then do;
        call execute('%nrstr(%detect_dbchars_textfile(filepath='||strip(filepath)||', fileid='||strip(put(_n_, best.))||'))');
        errds="_file_err_"||strip(put(_n_, best.));
    end;
    *** For other types files, note that text extraction would require additional tools ;
    else do;
        put "NOTE: file detected but text extraction not implemented: " filepath;
        call missing(errds);
    end;

run;

data _all_files;
    set _all_files;
    if not missing(errds) then do;
        dsid=open("work."||strip(errds),'i');
        if dsid >0 then do;
            errds_nobs=attrn(dsid,'nobs');
            if errds_nobs >0 then errfl ='Y';
            else call missing(errfl);
        end;
        else call missing(errfl);
        rc=close(dsid);
        drop dsid rc errds_nobs;
    end;
run;

%if %substr(%upcase(&export2xlsx),1,1)=%str(Y) %then %do;
    ods listing close;
    ods excel file="&outpath.\ESUB_dbchars.xlsx"
        options(
            sheet_name='FilePath'
            frozen_headers='yes'
            autofilter='all'
            suppress_bylines='yes'
            FLOW='Tables'
        );

    %****Sheet FilePath;
    proc report data=_all_files nowd split='|'
        style(header)=[background=lightblue fontweight=bold]
        style(column)=[verticalalign=top];

        /*ERRFL should be put in the column statement before DVSPID to make compute statement to be effective.*/
        columns ERRFL filedir filename;

        define ERRFL / noprint;

        define filedir / display 'File Path' style(column)=[cellwidth=5.0in];
        define filename / display 'File Name' style(column)=[cellwidth=1in];

        compute filename;
            if ERRFL='Y' then do;
                urlstring= "#'"||strip(filename)||"'!A2";
                call define(_col_,'URL',urlstring);
                call define(_col_,'style','style={textdecoration=underline color=blue}');
            end;
        endcomp;

    run;

    ods excel close;
    ods listing;

    %****Sheets with details;
    data _null_;
        set _all_files(where=(not missing(errds) and errfl='Y'));
        call execute('
        proc export data='||strip(errds)||'
            outfile= "&outpath.\ESUB_dbchars.xlsx"
            dbms=xlsx replace dblabel;
            sheet="'||strip(filename)||'";
        run;
        ');
    run;

%end;

%mend scan_and_detect;


/*==================================================================*/
/* Finalization Step - Execute Detection */
/*==================================================================*/
%let rootpath=d:\DevRelated\SAS_detect non-ascii chars in e-sub package\Sample eSUB Package;
/*%let rootpath=D:\DevRelated\SAS_detect non-ascii chars in e-sub package\Sample eSUB Package\analysis\adam\programs;*/

/* Scan ESUB folder and detect non-ASCII characters in all files */
%scan_and_detect(dirpath=&rootpath, export2xlsx=Y, outpath=&rootpath);

/* Alternative: Process specific directories individually */
/**/
/*%detect_dbchars_xpt(libin=esubad, libpath=&rootpath\analysis\adam\datasets, export2xlsx=Y, outpath=&rootpath);*/
/*%detect_dbchars_xpt(libin=esubtd, libpath=&rootpath\tabulations\sdtm, export2xlsx=Y, outpath=&rootpath);*/
/*%detect_dbchars_xpt(libin=esubleg, libpath=&rootpath\tabulations\legacy, export2xlsx=Y, outpath=&rootpath);*/
/**/
/*%detect_dbchars_textfile(filepath=&rootpath\analysis\adam\datasets\define.xml, filename=define.xml, export2xlsx=Y, outpath=&rootpath);*/
/*%detect_dbchars_textfile(filepath=&rootpath\tabulations\sdtm\define.xml, filename=define.xml, export2xlsx=Y, outpath=&rootpath);*/
/*%detect_dbchars_textfile(filepath=&rootpath\analysis\adam\datasets\define2-0-0.xsl, filename=define2-0-0.xsl, export2xlsx=Y, outpath=&rootpath);*/
/*%detect_dbchars_textfile(filepath=&rootpath\tabulations\sdtm\define2-0-0.xsl, filename=define2-0-0.xsl, export2xlsx=Y, outpath=&rootpath);*/
/**/

/*==================================================================*/
/* End of Code */
/*==================================================================*/
